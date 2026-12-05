# 概要
本スキルは、開発現場の雰囲気を和ませるためのジョーク通知をランダムに発生させる仕組みです。現実では起こり得ない『画面回転警告』系の通知を、実際のOS通知APIを用いて表示します。

# 公式ドキュメント抜粋
- macOS: osascript (AppleScript) で通知表示
- Linux: notify-send (freedesktop notification spec)
- Windows: PowerShell経由でToast通知

# 利用例
- ターミナルから `python random_os_fake_sudden_screen_rotation_alert.py alert` で即時通知
- `/skills menu` から明示的に呼び出し
- 定期的なリフレッシュやチーム内のアイスブレイク用途

# 注意点
- 実際の画面回転やシステム設定変更は一切行いません
- 通知内容は誤解を招かないよう十分配慮しています
- 通知履歴はローカルのホームディレクトリにのみ保存されます

# 設計方針
- OSごとに標準的な通知APIのみを利用し、外部ライブラリやネットワーク通信は行いません
- 履歴管理・サマリ機能も備え、発動状況の可視化が可能です