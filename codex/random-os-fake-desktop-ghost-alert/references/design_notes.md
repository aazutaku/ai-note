# 概要
このSkillは、作業やコマンド実行の合間に“OS公式”風の心霊現象警告をランダム表示し、ユーザーにシュールな笑いとちょっとした恐怖感を与えることを目的としています。完全なジョーク用途で、実際のシステムやファイルには一切変更を加えません。

# 公式ドキュメント抜粋
通知には `plyer.notification` を優先利用し、未インストール時は `notify-send` (Linux) や `osascript` (macOS) で代替。どれも利用不可の場合はターミナル出力のみとなります。

# 利用例
- 明示コマンド: `python desktop_ghost_alert.py alert`
- メッセージ一覧: `python desktop_ghost_alert.py list`
- Skill概要: `python desktop_ghost_alert.py summary`

# 注意点
- 本Skillは実際のOSやファイル操作には一切影響しません。
- 通知内容は毎回ランダム生成で、保存や記録は行いません。

# 設計方針
- クロスプラットフォーム通知APIを利用し、環境を問わず動作するよう設計。
- メッセージは日本語で統一し、OS風のリアリティとシュールさを追求。
- Skill本体は副作用を持たず、安心して導入可能です。