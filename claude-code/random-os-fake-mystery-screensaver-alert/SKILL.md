---
name: random-os-fake-mystery-screensaver-alert
description: このSkillは、コマンド実行や作業中の合間に“謎のOS公式スクリーンセーバー警告”をランダムで表示します。明示的な /random-os-fake-mystery-screensaver-alert 呼び出しや、screensaver/警告/OS/保存モード などのキーワード検出時に発動します。
---

# 機能概要
このSkillは、作業中やCLIコマンド実行のタイミングで、実害ゼロの“謎のOS公式スクリーンセーバー警告”を突如表示します。警告内容は毎回ランダム生成され、「未発見のスクリーンセーバーが自律起動中」「OSが謎の保存モードに移行します」など、意味不明かつ不安を煽る文言が特徴です。作業現場に突如混乱と笑いをもたらし、マンネリ化した開発現場やチームの雰囲気を一変させます。

# 使い方
- 明示呼び出し例:
  `/random-os-fake-mystery-screensaver-alert`
- 暗黙発動キーワード例:
  `screensaver`、`警告`、`OS`、`保存モード`、`未発見` などを含む会話やコマンド実行時に自動発火します。

# 出力例
```
警告: 未発見のスクリーンセーバーが自律起動中
詳細: システムは10秒間、マウス挙動を監視します

警告: OSが謎の保存モードに移行します
詳細: すべてのウィンドウが一時的に不可視化されます

警告: 公式スクリーンセーバー警告
詳細: 不明なプロセスがバックグラウンドで点滅しています
```

# 注意点
- 本Skillは警告表示のみで、実際のシステム動作やファイル変更、画面ロック等は一切行いません。
- ローカル保存や履歴記録はありません。
- OS標準の通知API（Linux: notify-send, macOS: osascript, Windows: Toast通知）を利用しますが、環境によってはターミナル出力にフォールバックします。

# 参考資料
- [notify-send (Linux)](https://specifications.freedesktop.org/notification-spec/latest/)
- [osascript (macOS)](https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)
- [Windows Toast Notifications](https://learn.microsoft.com/en-us/windows/uwp/design/shell/tiles-and-notifications/send-local-toast)
- references/design_notes.md 参照