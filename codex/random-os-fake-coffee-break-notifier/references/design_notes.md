# 概要
このSkillは、作業効率化やリフレッシュを目的として、シュールな「OS公式」風コーヒーブレイク通知をランダムに発動します。作業に没頭しがちなユーザーへ、ユーモアを交えた休憩推奨を行い、気分転換やコミュニケーションのきっかけを提供します。

# 公式ドキュメント抜粋
- Python subprocess: https://docs.python.org/ja/3/library/subprocess.html
- notify-send (Linux): https://man.archlinux.org/man/notify-send.1
- osascript (macOS): https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html

# 利用例
- 長時間のコーディングやチャットセッション中、自動で定期的に通知を表示
- 「コーヒー」「休憩」などの単語が現れた際に即座に通知
- 明示コマンドによる手動発動

# 注意点
- デスクトップ通知はOS依存。Linux/macOS/Windowsで挙動が異なる場合あり
- 通知内容は固定リストからランダム抽出
- ログはローカルに保存されません

# 設計方針
- 環境構築不要・即動作・他Skillと競合しないことを重視
- OS標準APIのみ利用し、外部依存は極力排除
- ユーザーの作業リズムを壊さず、適度な頻度で発動する設計