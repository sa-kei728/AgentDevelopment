終わった項目だけに印を付けます。確認しなかった項目は、理由を書いてください。すぐに終わらないことは、別のissueにします。ルールは`docs/rules.md`(日本語は`docs/ja/rules.md`)にあります。

<!-- Monthly inspection. Tick only what is done, and say why something was left out. Change this list to fit the project. -->

### 依存パッケージ

- [ ] Dependabotのプルリクエストを確認し、チェックが通ったものをマージした
- [ ] 既知の脆弱性の警告が0件である
- [ ] Dependabotが見ないものを確認した(言語やOSのバージョン、手で固定したバージョンなど)

### 対応環境

- [ ] 対応しているOS、言語、フレームワークに、新しいバージョンや、サポートの終了が近いものがないかを確認した

### issueとリリース

- [ ] 3か月動きのないissueを、続ける、待つ、閉じるのどれかに決めた
- [ ] 脆弱性の報告と、返事をしていないissueやプルリクエストがない
- [ ] 前のリリースの後の変更を見て、新しいバージョンをリリースするかを決めた

### ルールと設定

- [ ] GitHubの設定が、`docs/rules.md`の表とファイルのとおりである(`python3 scripts/setup_github.py --check`)
- [ ] クラウドを使う場合、その設定が、リポジトリのファイルと`docs/rules.md`の「Cloud settings as code」の記録のとおりである
- [ ] この1か月に守れなかったルールや、不要になったルールがないかを見直した
