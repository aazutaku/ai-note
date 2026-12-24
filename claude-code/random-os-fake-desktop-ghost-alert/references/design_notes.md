# 概要
このSkillは、作業中やコマンド実行の合間、または特定のキーワード検出時に、OS風の心霊現象警告をランダムに表示します。完全ジョーク用途で、実際のファイルやシステムには一切影響を与えません。

# 公式ドキュメント抜粋
- [notify-send (Linux)](https://specifications.freedesktop.org/notification-spec/latest/)
- [osascript (macOS)](https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)
- [Windows Toast Notification](https://docs.microsoft.com/en-us/windows/uwp/design/shell/tiles-and-notifications/toast-notifications-overview)

# 利用例
- `/random-os-fake-desktop-ghost-alert` で即時警告
- コードや会話に「心霊」「幽霊」などが出現した際の自動発動

# 注意点
- ローカルにログを保存しますが、個人情報やファイル操作は一切行いません。
- 通知APIが利用できない環境では標準出力のみになります。

# 設計方針
クロスプラットフォームな通知APIを活用し、どのOSでも一貫したユーザー体験を提供します。履歴やサマリもCLIで簡単に確認できるよう設計しています。