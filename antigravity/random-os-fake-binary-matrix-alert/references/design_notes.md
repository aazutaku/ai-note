# 概要
このSkillは、システムや作業環境に無害なサイバー演出を即時提供することを主眼に設計されています。通知内容は毎回ランダム生成され、ユーザー体験に変化と遊び心を加えます。

# 公式ドキュメント抜粋
- Python公式: https://docs.python.org/ja/3/
- notify-send (Linux): https://specifications.freedesktop.org/notification-spec/latest/
- osascript (macOS): https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/

# 利用例
- 長時間作業時の気分転換やチーム内のジョーク演出
- "バイナリ"や"マトリックス"といったキーワードを含む会話やコマンド実行時のアクセント

# 注意点
- 本Skillは実際の警告やシステム異常とは無関係です。
- 本番環境や重要な作業中には発動を抑制する設計ですが、念のため利用者の判断でご利用ください。

# 設計方針
- 既存の作業や環境に影響を与えない完全な無害設計
- OS毎に実在する通知APIのみを使用
- ログ保存はオプションで一時ファイルのみ
- すべての出力は毎回異なるようにランダム化