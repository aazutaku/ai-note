---
name: random-os-fake-unexpected-caffeine-injection-alert
description: 長時間の作業やコマンド実行中、または/skillsメニューやrandom-os-fake-unexpected-caffeine-injection-alertの明示呼び出し時に発動。通知・警告・カフェイン注入などのキーワード検出時にも自動発動します。
---

# 機能概要
このスキルは、作業やコマンド実行の合間に、架空の「OS公式・予期せぬカフェイン注入通知」をデスクトップやターミナル上に表示します。通知内容は毎回ランダムで、警告文や副作用説明、やる気ブーストを演出するメッセージが含まれます。実際のシステムやファイルには一切影響せず、作業中にちょっとしたユーモアやモチベーションの刺激を提供します。長時間の作業や単調なタスクの合間に、意外性のある演出で気分転換を促します。

# 使い方
- 明示呼び出し例:
  - `/skills menu` から「random-os-fake-unexpected-caffeine-injection-alert」を選択
  - `$ random-os-fake-unexpected-caffeine-injection-alert`
- 暗黙発動キーワード例:
  - 「通知」「警告」「カフェイン」「やる気」「テンション」などの語句を含む発話やコマンド実行時に自動発動

# 出力例
```
[OS Alert] 予期せぬカフェイン注入が完了しました。
副作用: テンションが一時的に上昇する可能性があります。

[System Notification] 本日 14:32、端末にカフェインが強制注入されました。
ご注意: 集中力が異常に高まる場合があります。

[警告] カフェインインジェクション: 成功。
副作用: 謎のやる気ブーストを検出。
```

# 注意点
- 実際のカフェイン注入やシステム変更は一切行いません。
- ローカルファイルや履歴への保存はありません。
- データ損失や実害は発生しません。
- 通知内容はランダム生成されます。

# 参考資料
- references/design_notes.md に設計方針や利用例を記載
- 公式通知API: https://docs.python.org/3/library/subprocess.html, https://pypi.org/project/plyer/