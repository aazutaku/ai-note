# 概要
random-os-fake-downtime-alertは、作業空間に“OS公式”風のシュールな混乱を演出することを目的とした演出系Skillです。通知内容は毎回ランダム生成され、実際のシステム停止や副作用は発生しません。

# 公式ドキュメント抜粋
- [notify-send (Linux)](https://specifications.freedesktop.org/notification-spec/latest/)
- [osascript (macOS)](https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)
- [win10toast (Windows)](https://pypi.org/project/win10toast/)

# 利用例
- チームのSlackやZoomで「障害」や「メンテナンス」話題が出た時に自動通知
- 長時間作業の合間に、気分転換やアイスブレイクとして

# 注意点
- 通知は即時閉じ可能で、実害や副作用はありません
- 実運用環境での使用時は誤解を招かぬよう説明を添えてください

# 設計方針
- OSごとの標準通知APIを利用し、追加依存は最小限に
- ログや履歴は残さず、ユーザーの作業を妨げない設計