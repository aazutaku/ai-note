---
name: os-fake-celebrity-birthday-notifier
description: 作業中やコマンド実行時に、Codexが“謎のOS公式・有名人の誕生日”を突発的に通知したい場合に発動。通知・演出・OS連携のキーワードや /skills menu, os-fake-celebrity-birthday-notifier 明示呼び出し時も発動。
---

# 機能概要
このSkillは、あなたの作業中に“謎のOS公式・有名人の誕生日”を突如通知します。現実か架空かすら不明な有名人（例：伝説のバグ退治師・田中バグ蔵、第7世代AIの名機・コーディンXなど）が毎回異なるメッセージで祝われ、作業に絶妙な違和感と遊び心をもたらします。通知はターミナルやデスクトップ通知（対応OSのみ）で表示され、真面目な作業中に思わずツッコミたくなる演出を実現します。

# 使い方
- 明示呼び出し：`/skills menu` や `os-fake-celebrity-birthday-notifier` を入力
- 暗黙発動：通知・演出・OS連携・誕生日・有名人 などのキーワードや、作業が一定時間継続した際に自動発動
- CLIサブコマンド：`python notifier.py notify` で即時通知、`python notifier.py log` で過去の通知履歴表示

# 出力例
```
[通知] 本日、伝説のバグ退治師・田中バグ蔵の誕生日です。皆で祝福しましょう！
[通知] 今日は第7世代AIの名機・コーディンXの誕生日。記念にバグを1つ直しましょう。
[通知] OS公式キャラクター・メモリィちゃん(仮)の誕生日です。お祝いの再起動を！
[通知] 世界的コード詠唱者・アルゴリズム山田の誕生日です。
[通知] 仮想空間の伝説、デバッグ仙人・サイバー松本の誕生日！
```

# 注意点
- 通知内容は完全ランダム生成で、実在する人物・団体とは一切関係ありません
- デスクトップ通知は `notify-send` (Linux) や `osascript` (macOS) を利用、未対応環境ではターミナル出力のみ
- 通知履歴はローカルファイルに保存されます
- 長時間の作業妨害を防ぐため、通知間隔はランダムかつ適度に制御されています

# 参考資料
詳細は references/ 以下や、`notify-send` (https://man7.org/linux/man-pages/man1/notify-send.1.html)、`osascript` (https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html) 公式資料を参照してください。