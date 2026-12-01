# 概要
本Skillは、作業中に“謎の有名人”の誕生日通知をランダムに生成・表示することで、ユーザーの集中力や気分に適度な揺らぎを与えるユーモラスな演出を目的としています。

# 公式ドキュメント抜粋
- Python公式 random, argparse, datetime
- OS通知API: notify-send (Linux), osascript (macOS), win10toast (Windows)

# 利用例
- コマンド: `python birthday_notifier.py notify` で即時通知
- 履歴参照: `python birthday_notifier.py history --limit 5`
- 無操作自動通知: `python birthday_notifier.py idle --minutes 60`

# 注意点
- 実在の著名人は含めず、完全な架空・半架空キャラのみを通知対象としています。
- 履歴はローカルにのみ保存され、外部送信はありません。
- Windowsでの通知には win10toast のインストールが必要です。

# 設計方針
- 予想不能な名前・肩書・祝辞を複数パターンで生成
- 通知頻度やタイミングは作業を妨げないよう調整
- OSごとに適切な通知APIを選択し、クロスプラットフォーム対応
