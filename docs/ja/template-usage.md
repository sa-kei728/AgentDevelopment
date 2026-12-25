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
| `docs/` | 英語の文書 |
| `docs/ja/` | 日本語訳(英語版と同じファイル名) |
| `scripts/` | [開発ツール](tools.md)の導入スクリプト |
| `.editorconfig`、`.gitattributes`、`.gitignore` | 言語に依存しない既定の設定 |

## リポジトリを作成する

GitHub で **Use this template** > **Create a new repository** を選びます。GitHub CLI では次のとおりです。

```sh
gh repo create <new-repo> --template <owner>/AgentDevelopment --private --clone
```

テンプレートの管理者は、事前に **Settings > General > Template repository** を有効にしてください。

## 新しいリポジトリのチェックリスト

- [ ] `README.md` と `README.ja.md` を記入する。
- [ ] `AGENTS.md` にプロジェクトの概要とコマンドを記入する。
- [ ] 必要なら `LICENSE` を追加する。テンプレートには含まれていない。
- [ ] 使用する言語に合わせて `.gitignore` に除外設定を追加する。
- [ ] pstack を使い続けるか決める。外す手順は [harness.md](harness.md#取り外し) を参照。
- [ ] 日英併記が不要なら、`README.ja.md` と `docs/ja/`、それらへのリンク、`AGENTS.md` の翻訳ルールを削除する。
- [ ] `docs/template-usage.md` と `docs/ja/template-usage.md`、README からのリンクを削除する。

## 言語の方針

英語版を正本とします。日本語で読む場合は `README.ja.md` から始めると、ほかの文書は `docs/ja/` にまとまっています。変更するときは、両方の言語を同時に更新してください。
