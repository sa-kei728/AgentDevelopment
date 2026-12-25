# エージェントハーネス

[English](../harness.md)

このテンプレートは、AI を使った開発のためのスキル60個とサブエージェント2個をまとめた [pstack](https://github.com/cursor/plugins) を、Claude Code のプラグインとして宣言しています。pstack のファイルはリポジトリに含めていません。

普段は素のエージェントを使い、より厳密な進め方が必要な作業で pstack を使ってください。

## 導入

Claude Code 2.1.324 以降が必要です。`claude --version` で確認し、`claude update` で更新できます。

`.claude/settings.json` は使用するプラグインを宣言するだけで、ダウンロードはしません。clone するたびに1回、リポジトリのルートで実行してください。

```sh
claude plugin marketplace add cursor/plugins@3f7f415a493a0d5d42c8a178469f0146e8e7f6a1 --scope project
claude plugin install pstack@cursor-plugins --scope project
```

その後、Claude Code を再起動します。`claude plugin list` で `pstack@cursor-plugins` が有効と表示されれば完了です。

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

指示の内容が確認なしに変わらないよう、pstack は特定のコミットに固定しています。現在の固定先はバージョン 0.15.51 です。

1. [cursor/plugins](https://github.com/cursor/plugins/commits/main/harness/pstack/claude-code) で変更内容を確認し、使用するコミットを決めます。
2. 40文字の完全な SHA を指定して実行します。1つ目のコマンドで `.claude/settings.json` の固定先も更新されます。

   ```sh
   claude plugin marketplace add cursor/plugins@<commit-sha> --scope project
   claude plugin update pstack@cursor-plugins --scope project
   ```

3. この文書と英語版の SHA とバージョンを更新し、コミットします。

Claude Code が保持するマーケットプレイスのコピーは、ユーザーごとに1つです。同じ PC の複数のリポジトリで異なるコミットに固定している場合、以後の導入と更新には最後に追加したものが使われます。

## 取り外し

```sh
claude plugin uninstall pstack@cursor-plugins --scope project
claude plugin marketplace remove cursor-plugins --scope project
```

`.claude/settings.json` に `cursor-plugins` の記述が残っていないことを確認します。その後、この文書と英語版、それらへのリンクを削除してください。

## cursor/plugins を使う理由

[backnotprop/pstack](https://github.com/backnotprop/pstack) は、`cursor/plugins` にある pstack のミラーです。Claude Code 用のプラグイン定義がないため、このテンプレートでは Claude Code 向けの版がある元のリポジトリを使っています。ミラー独自の修正は含まれません。ほかのエージェントで使う場合は、ミラーの README を参照してください。

pstack は MIT License で公開されています。
