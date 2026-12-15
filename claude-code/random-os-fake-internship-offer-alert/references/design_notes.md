# 概要
このSkillは、作業中やコマンド実行の合間に、現実には存在しない企業や役職から突然“内定通知”を表示することで、気分転換やネタ投入を目的としています。通知内容は毎回ランダム生成され、現実と混同されないよう明らかなジョーク文面となっています。

# 公式ドキュメント抜粋
- Python subprocess: https://docs.python.org/ja/3/library/subprocess.html
- notify-send (Linux): https://specifications.freedesktop.org/notification-spec/latest/
- osascript (macOS): https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/

# 利用例
- `/random-os-fake-internship-offer-alert` を明示的に実行
- コードレビューやチーム作業中の話題作り
- 長時間作業時の息抜き

# 注意点
- 本Skillは完全なジョーク用途であり、実際の採用活動や企業とは一切関係ありません。
- 通知はローカル端末にのみ表示され、ログやファイルには自動保存されません。
- 意図しないタイミングでの暴発を防ぐため、キーワード検出や発動条件は慎重に設計されています。

# 設計方針
- メッセージバリエーションを豊富にし、毎回異なる“カオス”な通知体験を提供
- OSごとの通知APIを自動判別し、クロスプラットフォーム対応
- 明示呼び出しとキーワード検出の両方に対応し、柔軟な利用が可能