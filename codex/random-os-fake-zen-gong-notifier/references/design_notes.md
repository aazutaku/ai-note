# 概要
本Skillは、作業中にOS公式風の禅メッセージをランダムに通知することで、開発者の集中力や気分転換をサポートします。メッセージは毎回異なり、シュールかつ哲学的な内容で、正気度のリセットやユーモアの提供も目的としています。

# 公式ドキュメント抜粋
- Python subprocess: https://docs.python.org/3/library/subprocess.html
- notify-send (Linux): https://specifications.freedesktop.org/notification-spec/latest/
- osascript (macOS): https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/
- Windows Toast通知: https://docs.microsoft.com/en-us/windows/uwp/design/shell/tiles-and-notifications/send-local-toast

# 利用例
- 10分間無操作時の自動通知
- 「集中したい」「リラックス」などの会話後に明示呼び出し
- ターミナルから `python zen_gong_notifier.py once` で即時通知

# 注意点
- 通知APIはOS依存のため、環境によってはターミナル出力のみとなる場合があります
- メッセージの保存や履歴機能はありません
- データ損失や環境破壊リスクはありません

# 設計方針
- OS横断的な通知APIを利用し、安全性・非破壊性を重視
- メッセージ内容は拡張・カスタマイズ可能
- 長時間利用でもシステム負荷が極小になるよう設計