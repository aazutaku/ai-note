# 概要
このSkillは、作業中の開発者に“気分天気”という架空のステータスをランダム表示し、現場にユーモアや癒しをもたらすことを目的としています。実用性はありませんが、会話や気分転換のきっかけとして活用できます。

# 公式ドキュメント抜粋
- [Python random](https://docs.python.org/ja/3/library/random.html): ランダム選択に利用
- [osascript](https://ss64.com/osx/osascript.html): macOS通知
- [notify-send](https://wiki.archlinux.jp/index.php/Desktop_notifications): Linux通知

# 利用例
- チームの朝会で「今日の気分天気」を表示し、話題作りに
- ターミナルやメニューバーに定期表示して、開発現場の空気を和らげる

# 注意点
- 実際の気分や天気とは無関係です
- ファイル書き込みや外部API利用はありません
- Windows通知は標準実装していません（拡張可能）

# 設計方針
- シンプルな構造で安全性重視
- ランダム性と多様な気分天気で飽きさせない
- OS通知APIは実在のもののみ使用