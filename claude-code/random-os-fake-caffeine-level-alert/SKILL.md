---
name: random-os-fake-caffeine-level-alert
description: このSkillは、作業中やコマンド実行の合間に“カフェイン残量警告”をOS通知やターミナルにランダム表示します。長時間作業・集中・break・コーヒー・疲労・alertなどのキーワードや明示コマンドで発動します。
---

# 機能概要
random-os-fake-caffeine-level-alertは、エンジニアの作業中に突如“謎のOS公式・カフェイン残量通知”をランダムに出現させるSkillです。血中カフェイン濃度や集中力の推定値など、根拠のない警告や推測メッセージを生成し、ユーザーにコーヒーブレイクを促す“無意味な緊張感”を演出します。通知はデスクトップ（OS通知API）またはターミナルに表示され、作業の合間に思わず笑ってしまう体験を提供します。

# 使い方
- 明示呼び出し例: `/random-os-fake-caffeine-level-alert`
- 暗黙発動キーワード例: 「break」「コーヒー」「集中力」「疲労」「眠気」「alert」「long work」「coffee」などを含む文脈やコマンド実行時に自動発動します。

# 出力例
```
[OS通知] 警告: あなたの血中カフェイン濃度が枯渇寸前です！推定残量: 12mg (コーヒー0.2杯分)
[Terminal] 推定: 現在の集中力はコーヒー1.1杯分。補給を推奨します。
[OS通知] 謎のOS公式: 眠気検出。カフェインレベル: 8% (要注意)
[Terminal] ALERT: カフェイン依存度が危険域に到達しました。
[OS通知] 推定: 最終摂取から4時間経過。カフェイン残量: 0.6杯分
```

# 注意点
- このSkillは実際の健康状態やカフェイン摂取量を一切計測しません。
- 生成される数値や推定は完全にランダムです。
- OS通知は`plyer`や`notify-send`等のAPIを利用します。環境によっては通知が表示されない場合があります。
- ローカルのファイルや設定には影響しません。

# 参考資料
- 参考: [plyer通知API公式](https://plyer.readthedocs.io/en/latest/) / [notify-send](https://man7.org/linux/man-pages/man1/notify-send.1.html)
- references/design_notes.md も参照してください。