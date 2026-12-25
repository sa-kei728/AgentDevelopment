# エージェントハーネス

[English](../harness.md)

このテンプレートは、pstack の日本語版である [pstack-jp](https://github.com/sa-kei728/pstack-jp) を、Claude Code のプラグインとして宣言しています。pstack は、AI を使った開発のためのスキル60個とサブエージェント2個をまとめたものです。スキル名とコマンドは英語、指示の内容は日本語です。pstack のファイルはリポジトリに含めていません。

普段は素のエージェントを使い、より厳密な進め方が必要な作業で pstack を使ってください。

## 導入

Claude Code 2.1.324 以降が必要です。`claude --version` で確認し、`claude update` で更新できます。

`.claude/settings.json` は使用するプラグインを宣言するだけで、ダウンロードはしません。clone するたびに1回、リポジトリのルートで実行してください。

```sh
claude plugin marketplace add sa-kei728/pstack-jp@749a6f2844726431f293a8abccbc5d7fb69c29c5 --scope project
claude plugin install pstack@pstack-jp --scope project
```

その後、Claude Code を再起動します。`claude plugin list` で `pstack@pstack-jp` が有効と表示されれば完了です。

自分のユーザー設定に、固定なしの `pstack-jp` をすでに追加している場合は、取得元が異なるため1つ目のコマンドが失敗します。その場合は飛ばして、2つ目だけを実行してください。使われるのは、固定した版ではなくユーザー設定の版です。

## 使い方

| コマンド | 用途 |
|---|---|
| `/pstack:poteto-help` | 作業に合うスキルを尋ねる。最初はここから |
| `/pstack:poteto-mode` | 複雑な作業を pstack の一連の手順で進める |
| `/pstack:setup-pstack` | 役割ごとに使うモデルを選ぶ |

- pstack は1つの作業で複数のサブエージェントを動かすことがあり、素のエージェントよりトークンを多く使います。
- `setup-pstack` の設定は `~/.claude/rules/pstack-models.md` に書き込まれます。これは個人用の設定で、自分のすべてのプロジェクトに適用され、リポジトリでは共有されません。
- 一部のスキルは Cursor の機能を前提としており、Claude Code では完全には動きません。

## 更新

指示の内容が確認なしに変わらないよう、pstack は特定のコミットに固定しています。現在の固定先は `749a6f2` で、pstack 0.15.51 をもとにしています。

1. [pstack-jp](https://github.com/sa-kei728/pstack-jp/commits/main) で変更内容を確認し、使用するコミットを決めます。
2. 40文字の完全な SHA を指定して実行します。1つ目のコマンドで `.claude/settings.json` の固定先も更新されます。

   ```sh
   claude plugin marketplace add sa-kei728/pstack-jp@<commit-sha> --scope project
   claude plugin update pstack@pstack-jp --scope project
   ```

3. この文書と英語版の SHA と pstack のバージョンを更新し、コミットします。

Claude Code が保持するマーケットプレイスのコピーは、ユーザーごとに1つです。同じ PC の複数のリポジトリで異なるコミットに固定している場合、以後の導入と更新には最後に追加したものが使われます。

## 取り外し

```sh
claude plugin uninstall pstack@pstack-jp --scope project
claude plugin marketplace remove pstack-jp --scope project
```

`.claude/settings.json` に `pstack-jp` の記述が残っていないことを確認します。その後、この文書と英語版、それらへのリンクを削除してください。

## pstack-jp を使う理由

元の pstack は、[cursor/plugins](https://github.com/cursor/plugins) で英語版が公開されています。[backnotprop/pstack](https://github.com/backnotprop/pstack) はそのミラーで、より多くのエージェントで動くように手を加えたものです。pstack-jp は、このミラーを日本語にしています。pstack-jp はミラーの更新を毎週取り込みますが、上記のとおり固定しているため、固定先を更新するまでこのテンプレートには反映されません。

英語版を使う場合は、[取り外し](#取り外し)の手順を `.claude/settings.json` の確認まで行い、同じ方法で `cursor/plugins` を追加して `pstack@cursor-plugins` を導入してください。どちらも名前が `pstack` なので、両方を同時に有効にしないでください。

pstack は MIT License で公開されています。
