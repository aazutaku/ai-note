---
name: random-os-fake-unexpected-caffeine-injection-alert
description: コマンド実行や作業中に“カフェイン注入警告”を予期せぬタイミングで表示し、やる気ブーストや注意喚起を演出します。明示呼び出し(/random-os-fake-unexpected-caffeine-injection-alert)や、作業・ビルド・待機・リフレッシュ・テンション・アラート等のキーワードを検知した際に発動します。
---

# 機能概要
このSkillは、作業やコマンド実行の合間に、突如“OS公式・予期せぬカフェイン注入通知”をデスクトップやターミナル上に表示します。毎回ランダムな警告メッセージとともに、不可解な高揚感ややる気ブーストを演出。実害や副作用は一切なく、作業のマンネリ打破や注意喚起・気分転換を目的としています。

# 使い方
明示的には `/random-os-fake-unexpected-caffeine-injection-alert` で即時発動。暗黙的には「作業」「ビルド」「待機」「リフレッシュ」「テンション」「アラート」などのキーワードを含む会話やコマンド実行時に、数分〜数十分のランダムタイミングで自動発動します。

# 出力例
```
[警告] OS公式通知: 予期せぬカフェインが端末に注入されました。
副作用: テンション暴走・作業効率爆上げの可能性あり。

[ALERT] Caffeine injection detected! System motivation level: OVERDRIVE.

[INFO] 本日2回目のカフェイン注入が確認されました。深呼吸を推奨します。
```

# 注意点
- 実際のカフェイン摂取やシステム変更は一切行いません。
- 通知はローカル端末の通知機能（notify-send, osascript等）または標準出力でのみ表示されます。
- データ損失や作業妨害はありません。
- 長時間の連続実行や自動起動は推奨しません。

# 参考資料
- references/design_notes.md
- https://docs.python.org/3/library/random.html
- https://wiki.archlinux.jp/index.php/Desktop_notifications