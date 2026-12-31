# テンプレートの使い方

[English](../template-usage.md)

このテンプレートは、言語やフレームワークを問わず、エージェントを活用した開発を始めるための土台です。新しいリポジトリの設定が終わったら、このファイルと英語版を削除してください。

## 含まれるもの

| パス | 用途 |
|---|---|
| `README.md`、`README.ja.md` | プロジェクト用 README のひな形 |
| `AGENTS.md` | すべてのコーディングエージェントに共通の指示 |
| `CLAUDE.md` | Claude Code に `AGENTS.md` を読み込ませる |
| `.claude/settings.json` | [pstack プラグイン](harness.md)の宣言と、そのファイルの読み取り許可 |
| `.claude/skills/pstack-auto/` | Claude Code が [pstack のスキルを選ぶ](harness.md#使い方)ための指示 |
| `.claude/skills/freeze-project/` | [開発を凍結し](#開発の凍結)、次に生かす手順 |
| `.claude/skills/refine-requirements/` | コンセプトを決め、[要求を見直す](#要求の見直し)手順と、どのプロジェクトでも共通の9つの指標 |
| `.claude/skills/track-work/` | [作業をissueに記録する](#作業をissueに記録する)ルール |
| `.github/ISSUE_TEMPLATE/`、`.github/pull_request_template.md` | issueとプルリクエストのひな形(日本語。英語の短い説明付き) |
| `.github/dependabot.yml` | 依存パッケージの更新を月に1回提案する |
| `.github/workflows/inspection.yml`、`.github/inspection.md` | 毎月の定期点検のissueを作る(日本語) |
| `.github/release-checklist.md` | [リリース前のチェックリスト](rules.md#リリース前のチェックリスト)のissueの元になる一覧(日本語) |
| `.github/workflows/user-todo.yml` | 人にしかできない作業を週に1回知らせる(日本語) |
| `.github/workflows/docs.yml`、`scripts/check_docs.py` | 日英の文書の構成がそろっていること、リンク先と名前を挙げた節があることを検査する |
| `SECURITY.md` | 脆弱性の報告方法 |
| `docs/` | 英語の文書。[開発と保守のルール](rules.md)を含む |
| `docs/ja/` | 日本語訳(英語版と同じサブフォルダーとファイル名) |
| `scripts/setup.sh`、`scripts/setup.ps1` | [開発ツール](tools.md)の導入スクリプト |
| `scripts/setup_github.py`、`.github/repository-settings.json`、`.github/rulesets/` | テンプレートから引き継がれない[GitHubの設定](rules.md#8-githubの設定)を入れる |
| `.editorconfig`、`.gitattributes`、`.gitignore` | 言語に依存しない既定の設定 |

## リポジトリを作成する

テンプレートの管理者は、事前に **Settings > General > Template repository** を有効にしてください。その後、次の順番で進めます。

1. **テンプレートから作る。** 新しいリポジトリは[公開](rules.md#公開と非公開)にします。GitHub で **Use this template** > **Create a new repository** を選び、できたリポジトリをクローンします。GitHub CLI では、次のとおりに自分でファイルをコピーします。Bash で実行します(Windows では Git Bash)。

   ```sh
   gh repo create <new-repo> --public --hash-algorithm sha256 --clone
   git clone --depth 1 https://github.com/<owner>/AgentDevelopment template-copy
   git -C template-copy archive HEAD | tar -x -C <new-repo>
   cd <new-repo>
   git add --all
   git add --chmod=+x scripts/setup.sh
   git commit -m "Initial commit from the template"
   git push -u origin HEAD:main
   ```

   `gh repo create --template` は使いません。このテンプレートはコミットを SHA-256 で保存していて、GitHub が SHA-1 で作ったリポジトリは空のままになるためです。1分たってもファイルがなければ、待っても解消しません。そのリポジトリをクローンし、2つ目のコマンドから続けます。

2. **設定のスクリプトを1回実行する。** 新しいリポジトリのフォルダーで行います。先に `.github/repository-settings.json` と `.github/rulesets/` を見ます。テンプレートから引き継がれない[GitHubの設定](rules.md#8-githubの設定)、[`main` を保護する](rules.md#main-の保護)ruleset、ラベルが入ります。`main` のrulesetは、検査 `Documents` を必須にします。`.github/workflows/docs.yml` を削除するつもりなら、先に `.github/rulesets/main.json` からこの検査を外します。

   ```sh
   python3 scripts/setup_github.py
   ```

3. **そのリポジトリのセッションに引き継ぐ。** 新しいリポジトリのフォルダーでエージェントのセッションを開き、下のチェックリストを進めるように依頼します。ここから先、そのリポジトリに書き込むのは、[そのセッション](rules.md#リポジトリごとに1つのセッション)だけです。

## 新しいリポジトリのチェックリスト

- [ ] `README.md` と `README.ja.md` を記入する。
- [ ] `AGENTS.md` に、プロジェクトの概要とコマンド、1つの言語だけで書く文書を記入する。
- [ ] 何かを作る前に、エージェントとコンセプトを決め、全体の見本を1つ見る。その後で、最初の要求を `docs/requirements.md` に書く。エージェントに、スキル `refine-requirements` に従うよう依頼する。要求を書かないプロジェクトでは、`AGENTS.md` のスキルについてのルールから `refine-requirements` を外し、`docs/rules.md` とその日本語版から、要求についての2行を削除する。スキルは残す。コンセプトのルールとスキル `freeze-project` が、その手順0を使う。
- [ ] リポジトリの設定で **Issues** が有効か確認する。issueを使わないプロジェクトでは、`.github/ISSUE_TEMPLATE/`、スキル `track-work` を削除し、`AGENTS.md` のスキルについてのルールからも外す。
- [ ] `AGENTS.md` には、新しい作業のルールを `sa-kei728/AgentDevelopment` にも反映するルールがある。別のリポジトリをテンプレートにしているなら名前を変え、なければこのルールを削除する。
- [ ] `docs/rules.md` の「Rules from the template」にある `COMMIT` をテンプレートの最新のコミットに書き換える。後から増えたルールをエージェントが見つけるために使う。テンプレートがなければ、この節と `AGENTS.md` のルールを削除する。
- [ ] `docs/rules.md` を読み、プロジェクトに合わせて変更する。
- [ ] 最初のプルリクエストをマージする前に、上の手順2の設定が入っていることを、`python3 scripts/setup_github.py --check` で確認する。
- [ ] ビルドとテストのコマンドができたら、[Agent Dispatcherへの登録](rules.md#dispatcherへの登録)を依頼する。Dispatcherを使わないなら、`docs/rules.md` にあるDispatcherの3つの節と、表のその行、監視されているかを確認する `AGENTS.md` のルールを削除する。
- [ ] 使うパッケージマネージャーを `.github/dependabot.yml` に追加する。
- [ ] `gh workflow run inspection.yml` で定期点検を試す。使わないなら、`.github/workflows/inspection.yml` と `.github/inspection.md`、`AGENTS.md` と `docs/rules.md` のルールを削除する。
- [ ] 週に1回の知らせの曜日と時刻を、`.github/workflows/user-todo.yml` で確認する。使わないなら、このファイルと、`docs/rules.md` の説明の段落を削除する。
- [ ] `.github/release-checklist.md` をプロジェクトに合わせて変更する。リリースをしないなら、このファイルと、`docs/rules.md` の説明と、`AGENTS.md` のルールを削除する。
- [ ] 必要なら `LICENSE` を追加する。テンプレートには含まれていない。
- [ ] 使用する言語に合わせて `.gitignore` に除外設定を追加する。
- [ ] pstack を使い続けるか決める。外す手順は [harness.md](harness.md#取り外し) を参照。
- [ ] 日英併記が不要なら、`README.ja.md` と `docs/ja/`、それらへのリンク、`AGENTS.md` の翻訳ルールを削除する。
- [ ] `docs/template-usage.md` と `docs/ja/template-usage.md`、README からのリンクを削除する。

## 既存のプロジェクトにルールを届ける

プロジェクトは、ルールの追加をここのissueで依頼し、テンプレートのセッションがルールを書きます。次のすべてに当てはまるときは、聞かずにマージします。issueを書いたのが利用者のアカウントで、利用者が依頼したルールだとissueに書いてあり、変更がそのルールだけで、差分をすべて読み、チェックがすべて通っているときです。ルールの意味を変えるほかのマージは、利用者に聞きます。

このようなプルリクエストの本文には、プロジェクトが何を変えればよいかを数行で書きます。セッションが、ファイル全体を比べなくても、変える場所を見つけられるようにするためです。

ルールはテンプレートに一度だけ追加します。[テンプレートのルールを取り込む](rules.md#テンプレートのルールを取り込む)の節があるプロジェクトは、それを自分で取り込みます。プロジェクトの一覧は、ここに書きません。古くなるうえ、非公開のリポジトリの名前が見えてしまうためです。

プロジェクトが自分で探すのを待ちません。ルールの変更をマージしたらすぐに、テンプレートのセッションが、連絡できるすべてのプロジェクトのセッションに、コミット、プルリクエスト、変えることを伝えます。[利用者に聞かずに](rules.md#テンプレートのルールを取り込む)マージまで済ませるように依頼します。動いていないセッションは、始めたときに自分で変更を見つけます。

この節ができる前に作ったプロジェクトは、新しいルールを探しません。テンプレートのルールを変えたときは、テンプレートを使うプロジェクトを調べます。

```sh
gh api graphql --paginate -f query='query($endCursor: String) { viewer { repositories(first: 100, after: $endCursor, ownerAffiliations: OWNER, isArchived: false) {
  pageInfo { hasNextPage endCursor }
  nodes { nameWithOwner createdAt templateRepository { nameWithOwner }
    agents: object(expression: "HEAD:AGENTS.md") { ... on Blob { text } }
    rules: object(expression: "HEAD:docs/rules.md") { ... on Blob { text } } } } } }' \
  --jq '"sa-kei728/AgentDevelopment" as $t | .data.viewer.repositories.nodes[]
    | select(.nameWithOwner != $t)
    | select(.templateRepository.nameWithOwner == $t or ((.agents.text // "") | contains($t)))
    | [.nameWithOwner, .createdAt, (if (.rules.text // "") | contains($t + "/compare/") then "takes in" else "MISSING" end)] | @tsv'
```

自分のリポジトリのうち、GitHubがテンプレートと結び付けているものと、`AGENTS.md` にテンプレートの名前があるものが表示されます。`MISSING` と表示されたリポジトリでは、この件の開いているissueを探し、なければ `Task` を作ります。内容はこの節と `AGENTS.md` のルールを追加することです。`COMMIT` には、プロジェクトを作った時点で最新だったテンプレートのコミットを書きます。その後の変更を漏らさないためです。

```sh
gh api "repos/sa-kei728/AgentDevelopment/commits?sha=main&until=CREATED_AT&per_page=1" --jq '.[0].sha'
```

[設定](rules.md#8-githubの設定)のスクリプトができる前に作ったプロジェクトには、テンプレートのクローンから設定を入れられます。先に比べます。

```sh
python3 scripts/setup_github.py --repo OWNER/NAME --check
```

## 要求の見直し

最初の要求を書く前に、エージェントは、コンセプトの7つの点を利用者と決めます。使う人と受け取る人、価値、良い例と悪い例、分野の知識、素材、判断する人、いちばん大きなリスクです。次に、本物の入力から手で作った全体の見本を1つ見せます。下の指標はこの代わりになりません。コンセプトが誤っていても、すべて満点になることがあります。

スキル [`refine-requirements`](../../.claude/skills/refine-requirements/SKILL.md) は、要求の書き方、漏れと矛盾の探し方、次の9つの指標の数え方をエージェントに指示します。

1. 理由がある要求
2. 内容が1つだけの要求
3. 意見に頼らず合否を決められる要求
4. 完了した機能の要求のうち、受け入れ条件がすべて確認するもの
5. 通ったテストに書かれている受け入れ条件
6. 決める場所が書かれている仮の数値
7. 要求か、ない理由がある品質特性(ISO/IEC 25010:2023)
8. 答えのある、インターフェースごとの異常な場合
9. 解決していない矛盾

1つのプロジェクトだけで数え方を変えないでください。結果を比べられなくなります。変えるときは、このテンプレートのスキルを変更します。各プロジェクトは、[テンプレートのルールを取り込む](rules.md#テンプレートのルールを取り込む)の節のとおりに、変更を自分で取り込みます。

実例は [runtime-inspector-for-zephyr](https://github.com/sa-kei728/runtime-inspector-for-zephyr/blob/main/docs/requirements.md) にあります。指標の一部を検査するスクリプトもあります。

残りの作業がすべて、配送のようなプロジェクトの外の都合を待っているとき、エージェントは要求も見直し、待つ間に作れるものを提案します。選ぶのは利用者で、選ぶ前には何も作りません。

## 開発の凍結

プロジェクトを停止するとき、エージェントはスキル [`freeze-project`](../../.claude/skills/freeze-project/SKILL.md) に従います。作業、定期点検、Dependabotのプルリクエストを停止し、リポジトリにそう書き、経過を振り返ります。続けて、そのプロジェクトや似たプロジェクトを始める前に、はっきりさせることを書き、どのプロジェクトにも役立つことをこのテンプレートに届けます。凍結を終えるのは利用者だけです。

## 作業をissueに記録する

人はひな形を使い、エージェントはスキル [`track-work`](../../.claude/skills/track-work/SKILL.md) に従います。どちらも同じ項目を求めるので、変更するときは両方を更新してください。

| 型 | 使うとき | 主な項目 |
|---|---|---|
| Bug | 文書のとおりに動かない | 起きたこと、期待した動作、再現手順、環境 |
| Feature | 新しい動作、または動作の変更 | 対応事項、機能に紐づく要求、Acceptance Criteria |
| Task | 作業中に見つかり、後でやること | やること、理由ときっかけ、完了の条件 |

型はひな形からGitHubが自動で付けます。組織でも個人のアカウントでも使えます。

## 言語の方針

英語版を基準とします。日本語で読む場合は `README.ja.md` から始めると、ほかの文書は `docs/ja/` にまとまっています。変更するときは、両方の言語を同時に更新してください。サブフォルダーも同じです。`docs/interfaces/cli.md` の翻訳は `docs/ja/interfaces/cli.md` です。決定の記録のように、プロジェクトの中でだけ読む文書は、1つの言語だけでもかまいません。その文書は `AGENTS.md` に書いてください。
