終わった項目だけに印を付けます。確かめなかった項目は、理由を書いてください。すぐに終わらないことは、別のissueにします。ルールは`docs/rules.md`(日本語は`docs/ja/rules.md`)にあります。

<!-- Monthly inspection. Tick only what is done, and say why something was left out. Change this list to fit the project. -->

### 部品

- [ ] Dependabotのプルリクエストを確かめ、チェックが通ったものをマージした
- [ ] 既知の脆弱性の警告が0件である
- [ ] Dependabotが見ないものを確かめた(言語やOSの版、手で固定した版など)

### 対応環境

- [ ] 対応しているOS、言語、フレームワークに、新しい版や、サポートの終わりが近いものがないかを確かめた

### issueとリリース

- [ ] 3か月動きのないissueを、続ける、待つ、閉じるのどれかに決めた
- [ ] 脆弱性の報告と、返事をしていないissueやプルリクエストがない
- [ ] 前のリリースの後の変更を見て、新しい版を出すかを決めた

### ルールと設定

- [ ] GitHubの設定が、`docs/rules.md`の表とファイルのとおりである(`python3 scripts/setup_github.py --check`)
- [ ] この1か月に守れなかったルールや、要らなくなったルールがないかを見直した
