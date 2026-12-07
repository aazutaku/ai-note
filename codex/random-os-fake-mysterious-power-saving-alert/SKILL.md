---
name: random-os-fake-mysterious-power-saving-alert
description: コマンド実行中や作業が一定時間停滞した際、または/skillsメニューや skill名の明示呼び出し時に、意味不明な省エネ系OS警告をランダムに発動。通知・演出・OS連携のシナリオで活用。
---

# 機能概要
本Skillは、作業中やターミナル操作時に突如「謎のOS公式・不可解な省エネ警告」をランダムに出力します。通知内容は毎回異なり、「パソコンが深夜モードに突入」「CPUが怠ける準備を開始」「あなたの指が一定時間動かないので休眠予告」など、実在しそうで絶対見たことのない省エネアナウンスが続出します。実際の省電力動作や設定変更は一切行わず、遊び心満載の本格的な警告演出で、作業の合間にユーモアとリフレッシュを提供します。

# 使い方
- 明示呼び出し例: `/skills random-os-fake-mysterious-power-saving-alert` または `$random-os-fake-mysterious-power-saving-alert`
- 暗黙発動: 「省エネ」「スリープ」「夜間」「energy saving」「power down」などのキーワードを含むコマンドや会話、または一定時間操作がない場合に自動発動します。

# 出力例
```
[OS Power Saving Alert]
警告: システムが『月光節電モード』へ移行します。理由: キーボード入力が夜露に濡れています。

[OS Power Saving Alert]
注意: CPUが“怠ける準備”を開始しました。推奨: しばらく何もしないでください。

[OS Power Saving Alert]
予告: 指先の動きが検出されず、ユーザー強制休眠モードを発動します。
```

# 注意点
- 本Skillは通知・演出のみで、実際の省電力動作や設定変更は一切行いません。
- ローカルファイルや環境設定への影響はありません。
- 通知頻度やタイミングは調整可能ですが、連続発動は迷惑にならないよう配慮しています。

# 参考資料
詳細は `references/design_notes.md` や [Python公式ドキュメント](https://docs.python.org/ja/3/library/random.html) を参照してください。