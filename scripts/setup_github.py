"""Makes the settings on GitHub that a template does not copy: rulesets, labels, and switches.

    python3 scripts/setup_github.py            show what would change, ask, and then do it
    python3 scripts/setup_github.py --check    only compare, and change nothing
    python3 scripts/setup_github.py --yes      do it without the question

The values are in .github/repository-settings.json and .github/rulesets/. It needs GitHub CLI (gh),
signed in with an account that administers the repository. A second run changes nothing.
It never changes a ruleset or a label that exists already: it says what differs, and leaves it to you.

Exit code: 0 when all is as in the files, or not available for this repository; 1 when something
differs or failed; 2 when it could not run.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SETTINGS = ROOT / ".github/repository-settings.json"
RULESETS = ROOT / ".github/rulesets"

# Where each setting is on GitHub: fields of the repository, its security features, and addresses of their own.
REPOSITORY_FIELDS = ("allow_auto_merge", "delete_branch_on_merge", "has_wiki")
SECURITY_FEATURES = ("secret_scanning", "secret_scanning_push_protection")
SWITCHES = {
    "dependabot_alerts": "vulnerability-alerts",
    "dependabot_security_updates": "automated-security-fixes",
    "private_vulnerability_reporting": "private-vulnerability-reporting",
}
WORKFLOW_PERMISSIONS = "default_workflow_permissions"

OK, CHANGE, DIFFERS, UNKNOWN, UNAVAILABLE = "ok", "change", "differs", "unknown", "not here"


class GitHubError(Exception):
    def __init__(self, status: int, message: str) -> None:
        super().__init__(message)
        self.status = status


@dataclass
class Request:
    method: str
    path: str
    body: Optional[dict[str, Any]] = None


@dataclass
class Item:
    """One setting: how it compares with the files, and what would correct it."""

    name: str
    state: str
    detail: str = ""
    request: Optional[Request] = None


@dataclass
class Repository:
    name: str
    data: dict[str, Any]

    @property
    def private(self) -> bool:
        return bool(self.data["private"])


def github(method: str, path: str, body: Optional[dict[str, Any]] = None) -> Any:
    command = ["gh", "api", "--method", method, path]
    if body is not None:
        command += ["--input", "-"]
    if shutil.which("gh") is None:
        raise GitHubError(0, "GitHub CLI (gh) was not found. Get it from https://cli.github.com")
    result = subprocess.run(
        command,
        input=None if body is None else json.dumps(body),
        capture_output=True,
        cwd=ROOT,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if result.returncode:
        message = result.stderr.strip() or f"gh ended with {result.returncode}"
        status = re.search(r"\(HTTP (\d+)\)", message)
        raise GitHubError(int(status.group(1)) if status else 0, message)
    return json.loads(result.stdout) if result.stdout.strip() else None


def refused(repository: Repository, error: GitHubError) -> bool:
    """Whether GitHub does not offer this here, such as rulesets in a private repository on the free plan."""
    return repository.private and error.status in (403, 404, 422)


def failure(repository: Repository, name: str, error: GitHubError) -> Item:
    return Item(name, UNAVAILABLE if refused(repository, error) else UNKNOWN, str(error))


# Switches


def read_switch(repository: Repository, address: str) -> bool:
    try:
        answer = github("GET", f"repos/{repository.name}/{address}")
    except GitHubError as error:
        if error.status == 404:  # GitHub answers like this when the switch is off.
            return False
        raise
    return True if answer is None else bool(answer["enabled"])


def read_setting(repository: Repository, key: str) -> Any:
    if key in REPOSITORY_FIELDS:
        return repository.data[key]
    if key in SECURITY_FEATURES:
        features = repository.data.get("security_and_analysis") or {}
        return features.get(key, {}).get("status") == "enabled"
    if key in SWITCHES:
        return read_switch(repository, SWITCHES[key])
    return github("GET", f"repos/{repository.name}/actions/permissions/workflow")[key]


def write_setting(repository: Repository, key: str, value: Any) -> Request:
    base = f"repos/{repository.name}"
    if key in REPOSITORY_FIELDS:
        return Request("PATCH", base, {key: value})
    if key in SECURITY_FEATURES:
        status = "enabled" if value else "disabled"
        return Request("PATCH", base, {"security_and_analysis": {key: {"status": status}}})
    if key in SWITCHES:
        return Request("PUT" if value else "DELETE", f"{base}/{SWITCHES[key]}")
    return Request("PUT", f"{base}/actions/permissions/workflow", {key: value})


def shown(value: Any) -> str:
    return {True: "on", False: "off"}[value] if isinstance(value, bool) else str(value)


def compare_setting(repository: Repository, key: str, value: Any) -> Item:
    try:
        current = read_setting(repository, key)
    except GitHubError as error:
        return failure(repository, key, error)
    if current == value:
        return Item(key, OK, shown(value))
    return Item(key, CHANGE, f"{shown(current)} -> {shown(value)}", write_setting(repository, key, value))


# Labels


def compare_labels(repository: Repository, labels: list[dict[str, str]]) -> list[Item]:
    items = []
    for label in labels:
        name = f"label {label['name']}"
        try:
            current = github("GET", f"repos/{repository.name}/labels/{quote(label['name'])}")
        except GitHubError as error:
            if error.status == 404:
                items.append(Item(name, CHANGE, "new", Request("POST", f"repos/{repository.name}/labels", label)))
            else:
                items.append(failure(repository, name, error))
            continue
        same = current["color"].lower() == label["color"].lower() and current["description"] == label["description"]
        items.append(Item(name, OK) if same else Item(name, DIFFERS, "another color or description"))
    return items


# Rulesets


def keyed(values: list[Any]) -> dict[str, Any]:
    """A list without its order: rules by their type, checks by their name, and exemptions by who has them."""

    def key(value: Any) -> str:
        if not isinstance(value, dict):
            return str(value)
        return str(value.get("type") or value.get("context") or f"{value.get('actor_type')} {value.get('actor_id')}")

    return {key(value): value for value in values}


def differences(wanted: Any, current: Any, place: str = "") -> list[str]:
    """What differs. Fields that the file does not name are left out, because GitHub adds some."""
    if isinstance(wanted, list) and isinstance(current, list):
        wanted, current = keyed(wanted), keyed(current)
        found = [f"{place}: {key} is not in the file" for key in current if key not in wanted]
    elif isinstance(wanted, dict) and isinstance(current, dict):
        found = []
    else:
        return [] if wanted == current else [f"{place}: {json.dumps(current)}, but {json.dumps(wanted)} in the file"]
    for key, value in wanted.items():
        inner = f"{place}.{key}" if place else key
        found += differences(value, current[key], inner) if key in current else [f"{inner} is missing"]
    return found


def compare_ruleset(repository: Repository, wanted: dict[str, Any], existing: list[dict[str, Any]]) -> Item:
    name = f"ruleset {wanted['name']}"
    rest = {key: value for key, value in wanted.items() if key != "name"}
    for ruleset in existing:
        if not differences(rest, ruleset):
            return Item(name, OK, "" if ruleset["name"] == wanted["name"] else f"has the name {ruleset['name']!a}")
    for ruleset in existing:
        if ruleset["name"] == wanted["name"]:
            return Item(name, DIFFERS, "; ".join(differences(rest, ruleset)))
    return Item(name, CHANGE, "new", Request("POST", f"repos/{repository.name}/rulesets", wanted))


def compare_rulesets(repository: Repository, rulesets: list[dict[str, Any]]) -> list[Item]:
    base = f"repos/{repository.name}/rulesets"
    try:
        listed = github("GET", f"{base}?includes_parents=false&per_page=100")
        existing = [github("GET", f"{base}/{ruleset['id']}") for ruleset in listed]
    except GitHubError as error:
        return [failure(repository, f"ruleset {ruleset['name']}", error) for ruleset in rulesets]
    return [compare_ruleset(repository, ruleset, existing) for ruleset in rulesets]


def required_checks(items: list[Item]) -> list[str]:
    """The checks that the new rulesets would require."""
    bodies = [item.request.body or {} for item in items if item.request and item.name.startswith("ruleset ")]
    rules = [rule for body in bodies for rule in body["rules"] if rule["type"] == "required_status_checks"]
    return [check["context"] for rule in rules for check in rule["parameters"]["required_status_checks"]]


def has_run(repository: Repository, check: str) -> bool:
    branch = repository.data["default_branch"]
    try:
        runs = github("GET", f"repos/{repository.name}/commits/{branch}/check-runs?per_page=100")
    except GitHubError:
        return False
    return any(run["name"] == check for run in runs["check_runs"])


# The run as a whole


def compare(repository: Repository) -> list[Item]:
    values = json.loads(SETTINGS.read_text(encoding="utf-8"))
    rulesets = [json.loads(path.read_text(encoding="utf-8")) for path in sorted(RULESETS.glob("*.json"))]
    items = [compare_setting(repository, key, value) for key, value in values["settings"].items()]
    return items + compare_labels(repository, values["labels"]) + compare_rulesets(repository, rulesets)


def show(items: list[Item]) -> None:
    for item in items:
        print(f"{'[' + item.state + ']':<11} {item.name}{': ' + item.detail if item.detail else ''}")


def open_repository(name: str) -> Repository:
    data = github("GET", f"repos/{name}")
    if not (data.get("permissions") or {}).get("admin"):
        raise GitHubError(0, f"The account of gh does not administer {data['full_name']}")
    return Repository(data["full_name"], data)


def apply(repository: Repository, items: list[Item]) -> list[Item]:
    """Makes the changes, reads everything again, and returns how it is now."""
    refusals = {}
    for item in items:
        if item.request is None:
            continue
        try:
            github(item.request.method, item.request.path, item.request.body)
        except GitHubError as error:
            refusals[item.name] = failure(repository, item.name, error)
    result = []
    for item in compare(open_repository(repository.name)):
        if item.state == CHANGE and item.name in refusals:
            item = refusals[item.name]
        elif item.state == CHANGE:
            state = UNAVAILABLE if repository.private else UNKNOWN
            item = Item(item.name, state, "GitHub took the change, but does not show it. Run --check later")
        result.append(item)
    return result


def explain(items: list[Item]) -> None:
    states = {item.state for item in items}
    if CHANGE in states:
        print("\n[change]: not as in the files yet. To make these changes, run the script without --check.")
    if DIFFERS in states:
        print("\n[differs]: exists already, so it was not touched. Correct it on GitHub, or correct the file.")
    if UNKNOWN in states:
        print("\n[unknown]: could not be read, made, or confirmed. The message says why.")
    if UNAVAILABLE in states:
        print("\n[not here]: GitHub does not offer it for this private repository, or the account may not do it.")
        print("Many settings need a public repository or a paid plan. Write down in docs/rules.md what is left out.")


def confirmed() -> bool:
    if not sys.stdin.isatty():
        print("\nNothing was changed. Without a terminal to ask in, --yes makes the changes.")
        return False
    if input("\nMake these changes? [y/N] ").strip().lower() in ("y", "yes"):
        return True
    print("Nothing was changed.")
    return False


def run(options: argparse.Namespace) -> int:
    repository = open_repository(options.repo or "{owner}/{repo}")  # gh fills in the braces.
    print(f"Repository: {repository.name} ({'private' if repository.private else 'public'})\n")
    items = compare(repository)
    show(items)
    if not options.check and any(item.request for item in items):
        for check in required_checks(items):
            if not has_run(repository, check):
                print(f"\nThe check {check!r} has not run on the newest commit of the default branch.")
                print("As long as it never runs, only an administrator can merge.")
        if options.yes or confirmed():
            print("\nAfter the changes:\n")
            items = apply(repository, items)
            show(items)
    explain(items)
    return 0 if all(item.state in (OK, UNAVAILABLE) for item in items) else 1


def repository_name(value: str) -> str:
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", value):
        raise argparse.ArgumentTypeError("use OWNER/NAME")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="only compare, and change nothing")
    mode.add_argument("--yes", action="store_true", help="make the changes without the question")
    parser.add_argument("--repo", type=repository_name, help="OWNER/NAME, if not the repository of this folder")
    try:
        return run(parser.parse_args())
    except GitHubError as error:
        print(error, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
