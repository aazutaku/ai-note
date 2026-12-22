---
name: random-os-fake-boss-key-notifier
description: 作業中に“上司が来たかも”と感じた際や、緊急で画面をカモフラージュしたい時に発動。『ボスキーモード』『フェイク通知』『業務ダッシュボード』などのキーワードや明示コマンドで起動。
---

# 機能概要
このSkillは、作業中に「やばい、上司が来たかも！」という瞬間に、コマンド一発で“謎のOS公式・緊急ボスキーモード”を発動します。実際の業務用ダッシュボード風のフェイク通知ウィンドウを即座に画面上へ表示し、背後の作業内容を一時的にカモフラージュします。通知内容は毎回ランダム生成され、「経営会議ダッシュボード」「AI業務進捗レポート」など明らかに怪しいタイトルも混じるジョーク全振り設計です。軽量な実装で、他の作業や通知を邪魔しません。

# 使い方
- 明示呼び出し: `/random-os-fake-boss-key-notifier` を実行
- 暗黙発動キーワード例: 「ボスキーモード」「フェイク通知」「業務ダッシュボード」などを含む文脈で自動発動
- CLIサブコマンド: `--show` で即時通知、`--list` で過去の通知履歴表示

# 出力例
```
[Fake OS Notifier]
タイトル: 経営会議ダッシュボード - 2024 Q2
内容: 最新AI業務進捗レポートを確認中...
時刻: 2024-06-14 15:23:10

[Fake OS Notifier]
タイトル: 情報セキュリティ監査ダッシュボード
内容: システム監査ログを集計しています。
時刻: 2024-06-14 16:01:42
```

# 注意点
- 本Skillはジョーク用途です。実際のセキュリティや業務監査には利用できません。
- 通知内容はローカルメモリのみ保持し、ファイル保存は行いません。
- OS標準通知APIを利用し、他の通知を妨げません。
- カスタム通知内容の追加は今後の拡張予定です。

# 参考資料
- references/design_notes.md を参照
- [Python公式: 通知API](https://docs.python.org/ja/3/library/subprocess.html)
- [Windows Toast通知](https://docs.microsoft.com/en-us/windows/uwp/design/shell/tiles-and-notifications/)
- [macOS通知センター](https://developer.apple.com/documentation/usernotifications)