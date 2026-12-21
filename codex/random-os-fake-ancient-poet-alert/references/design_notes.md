# 概要
本Skillは、コーディングや作業の合間に“古代詩人”や“謎のOS管理者”の格言・詩文を、ターミナル出力やOS通知としてランダムに表示することで、作業現場に文学的な混沌と遊び心をもたらすことを目的としています。

# 公式ドキュメント抜粋
- Linux通知: `notify-send` コマンド (https://linux.die.net/man/1/notify-send)
- macOS通知: `osascript` (https://ss64.com/osx/osascript.html)
- Windows通知: `win10toast` ライブラリ (https://github.com/jithurjacob/Windows-10-Toast-Notifications)

# 利用例
- CLIから `python random_poet_alert.py alert --os-notify` で即時発火
- `daemon` サブコマンドで一定間隔ごとに自動通知
- 履歴や集計もコマンドで確認可能

# 注意点
- 通知内容は完全に意味不明で、実用性はありません
- OS通知APIは環境依存のため、利用できない場合があります
- 履歴ファイルはホームディレクトリ直下にプレーンテキストで保存されます

# 設計方針
- 実在APIのみ使用し、CLIサブコマンドで柔軟に運用可能
- メンテナンス性と拡張性を重視し、詩句リストは簡単に追加可能
- シュールな演出と遊び心を最優先