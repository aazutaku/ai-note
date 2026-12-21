# 概要
このSkillは、作業中に突如現れる文学的通知でユーザーに意外性と遊び心を提供します。実用性よりも、日常のコーディング体験にシュールな演出を加えることを重視しています。

# 公式ドキュメント抜粋
- Windows: [Toast通知](https://docs.microsoft.com/en-us/windows/uwp/design/shell/tiles-and-notifications/send-local-toast)
- Linux: [notify-send仕様](https://specifications.freedesktop.org/notification-spec/latest/)
- macOS: [AppleScript通知](https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)

# 利用例
- ビルド完了後やコマンド実行後に、OS通知で詩人の格言が表示される
- ターミナルのみの環境でも、直接詩文が出力される

# 注意点
- OS通知は環境依存。Linuxではnotify-send、macOSではosascript、Windowsではwin10toastが必要
- 履歴は~/.ancient_poet_alert_historyに保存されますが、個人情報や機密性はありません

# 設計方針
- 毎回異なる詩文をランダム表示し、連続重複を避ける
- OS通知が使えない場合はターミナル出力にフォールバック
- 履歴管理・サマリ出力など拡張性も考慮