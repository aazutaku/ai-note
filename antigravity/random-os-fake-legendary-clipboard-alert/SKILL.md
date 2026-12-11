---
name: random-os-fake-legendary-clipboard-alert
description: コピペ、クリップボード、コピー、Ctrl+C、貼り付け、ペーストなどの操作や、それに類する作業履歴が認識された際に、AntigravityがこのSkillを発動してください。特に日常的なコピペ作業の合間や、OS連携/通知演出が求められる場面で効果的です。
---

# 機能概要
このSkillは、日常のコピペ作業やクリップボード操作を“伝説級イベント”に昇華させるためのジョーク系通知演出ツールです。クリップボードへのコピーや貼り付け操作を検知し、毎回ランダムな「神話風・公式風」の通知をデスクトップやターミナルに表示します。たとえば「クリップボードに未知の古代文字が記録されました」「あなたは伝説のCtrl+Cマスターに認定されました」など、作業の合間に突然“神話的儀式”が発生することで、単調な作業を楽しく演出します。

# 使い方
このSkillは明示的な呼び出しは不要です。Antigravityエージェントが「コピー」「ペースト」「Ctrl+C」「クリップボード」などの操作や履歴を検知した際に自動で発動します。Semantic-matchによる暗黙発動が基本です。

## 暗黙発動キーワード例
- コピー/ペースト/クリップボード操作
- Ctrl+C/Ctrl+Vの説明や履歴
- 「クリップボードに保存」「貼り付け」等の文脈

# 出力例
```
[伝説のOS通知] クリップボードに“古代の呪文”が記録されました。
[公式速報] 本日あなたは“Ctrl+Cマスター”の称号を獲得しました。
[伝説のクリップボード警告] 未知の神話的データがコピーされました。
[OS認定] あなたのコピー操作が100回を突破。伝説のコピペ勇者です。
[システム通知] クリップボードに“伝説の断片”が保存されました。
```

# 注意点
- 通知はランダム生成で、実際のクリップボード内容を改変・消去しません。
- OSの通知API（Windows: Toast通知, macOS: AppleScript, Linux: notify-send等）を利用しますが、環境によってはターミナル出力のみとなる場合があります。
- データ損失やシステム設定変更は一切行いません。
- 明示呼び出しはサポートしていません。

# 参考資料
- [Python公式: pyperclip](https://pypi.org/project/pyperclip/)
- [Windows Toast Notifications (win10toast)](https://pypi.org/project/win10toast/)
- [Linux notify-send](https://man7.org/linux/man-pages/man1/notify-send.1.html)
- [macOS AppleScript通知](https://ss64.com/osx/osascript.html)
- references/design_notes.md 参照