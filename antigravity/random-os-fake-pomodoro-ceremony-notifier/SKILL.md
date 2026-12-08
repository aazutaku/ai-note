---
name: random-os-fake-pomodoro-ceremony-notifier
description: ポモドーロタイマーの開始・中断・終了などのイベントに連動し、ランダムかつ壮大な“謎のOS公式ポモドーロ儀式通知”を発動します。pomodoro, timer, focus, break, notification などのキーワードや、タイマー操作時に自動発火します。
---

# 機能概要
このSkillは、ポモドーロタイマーの開始・中断・終了などのタイミングで、OSの通知機能やターミナルに“謎のOS公式・ポモドーロ開始の儀”をランダムな文言で表示します。通常の「タイマー開始」や「休憩通知」とは一線を画し、「今よりトマト儀式を執り行う！」「休息の刻を迎えよ、勇者よ」など、意味不明かつ壮大な通知が炸裂。開発現場や自宅の作業空間に笑いとカオスをもたらし、集中タイムの雰囲気を一変させます。真面目な通知に飽きた方や、チームの空気を和ませたい方に最適です。

# 使い方
このSkillは暗黙的に発動します。pomodoro, timer, focus, break, notification などのキーワードや、タイマーの開始・中断・終了イベントをトリガーとして自動的に通知が生成されます。明示的な呼び出しは不要です。

## 発動キーワード例
- "pomodoro start"
- "begin focus session"
- "take a break"
- "timer paused"

# 出力例
```
[OS通知] 公式より通達：今よりトマト儀式を執り行う！
[OS通知] 英雄よ、25分間の集中の刻が始まる。
[OS通知] 休息の刻を迎えよ、勇者よ。
[OS通知] 謎の管理者：作業の儀、ここに中断！
[OS通知] 叡智の神託：残り5分、運命を刻め。
```

# 注意点
- 通知文は完全にランダム生成され、実用性や業務連絡性はありません。
- OSの通知機能（notify-send/macOS通知/toastなど）を利用するため、環境によっては追加パッケージが必要です。
- ローカル保存や履歴管理は行いません。通知は一時的な演出です。
- 職場での利用時は空気を読んでください。

# 参考資料
- references/design_notes.md
- [Python公式通知ライブラリ](https://pypi.org/project/plyer/)
- [Pomodoro Technique公式](https://francescocirillo.com/pages/pomodoro-technique)