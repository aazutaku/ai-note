---
name: random-os-fake-zen-gong-notifier
description: このSkillは、長時間作業やコマンド実行の合間、または「一息」「集中」「リセット」などのキーワードを検知した際に発動します。明示的な呼び出しや、/skills menu、$skill-name mentionでも動作します。
---

# 機能概要
random-os-fake-zen-gong-notifierは、作業中やコマンド実行の合間に、OS公式を装った“禅の鐘”通知をデスクトップやターミナルにランダムで表示・鳴動させるSkillです。通知には「今こそ一息、無の境地へ」「考えるな、感じろ」「バグもまた人生」など、禅問答風の迷言が毎回異なる形で添えられます。これにより、開発現場に意図的な静寂や混乱をもたらし、集中力のリセットやユーモアによる気分転換を促進します。

# 使い方
- 明示呼び出し例: `/skills menu` から選択、または `$random-os-fake-zen-gong-notifier` とmention
- 暗黙発動キーワード例: 「一息」「集中」「リセット」「疲れた」「無心」などの語を含むチャットやコマンド履歴を検知
- ターミナル/デスクトップ通知は自動で発動します

# 出力例
```
[OS Zen Notifier] 禅の鐘が鳴ります…
今こそ一息、無の境地へ
(ゴーン…)

[OS Zen Notifier] バグもまた人生。
(ゴーン…)

[OS Zen Notifier] 考えるな、感じろ。
(ゴーン…)
```

# 注意点
- 通知は1分以上間隔を空けて発動し、連続発動や常駐化はしません
- ローカル環境の通知API（macOS: `osascript`, Linux: `notify-send`, Windows: `toast`）を自動判別して利用します
- サウンドはOS標準のベル音またはwavファイル再生を試みますが、再生不可環境ではテキストのみ
- ログや個人情報は保存しません

# 参考資料
- references/design_notes.md に詳細設計と公式API例を掲載
- [Zen Quotes API](https://zenquotes.io/)
- [Python notify2](https://github.com/caronc/apprise), [osascript](https://ss64.com/osx/osascript.html)