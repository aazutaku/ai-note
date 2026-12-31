---
name: random-os-fake-zen-gong-notifier
description: Antigravityがユーザーの作業中やコマンド実行の合間、または『集中』『休憩』『瞑想』『静寂』『バグ』『哲学』などのキーワードを含む状況で、突発的に“禅の鐘”風の哲学的メッセージ通知を表示する際に発動します。
---

# 機能概要
このSkillは、開発作業やコマンド実行の最中に、まるでOS公式のような“禅の鐘”通知をランダムに表示します。メッセージは「今こそ一息、無の境地へ」「思考の波を静めよ」「バグを手放しなさい」など、シュールかつ哲学的。集中を促したり、意図せぬ静寂や混乱を演出し、開発空間に新たな体験をもたらします。正気を試される10分間の“間”や、気分転換、チームのアイスブレイクにも最適です。

# 使い方
このSkillは明示的な呼び出しは不要です。Antigravityが「集中」「休憩」「瞑想」「静寂」「バグ」「哲学」などのキーワードや、長時間の作業・コマンド完了時などに自動で発動します。通知はデスクトップ（OSの通知API）またはターミナル上で表示されます。

# 出力例
```
[OS Zen Gong Notifier]
今こそ一息、無の境地へ。

[OS Zen Gong Notifier]
思考の波を静めよ。

[OS Zen Gong Notifier]
バグを手放しなさい。

[OS Zen Gong Notifier]
静寂は最高のデバッグ環境である。
```

# 注意点
- 本Skillはファイルやシステム設定を変更しません。通知内容は毎回ランダムで、記録や保存は行いません。
- デスクトップ通知はOSの標準API（macOS: osascript, Linux: notify-send, Windows: win10toast等）を利用します。
- 一部環境では通知が表示されない場合があります。

# 参考資料
詳細は references/design_notes.md を参照。OS通知APIの公式ドキュメントもご覧ください（例: https://specifications.freedesktop.org/notification-spec/latest/）。