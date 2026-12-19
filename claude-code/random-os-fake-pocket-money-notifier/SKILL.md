---
name: random-os-fake-pocket-money-notifier
description: このSkillは「おこづかい」「ボーナス」「報酬」などのキーワードや、作業の節目・リフレッシュタイミングで発動し、完全ランダムな“架空インセンティブ”通知を生成します。現実の金銭取引や個人情報とは一切無関係です。
---

# 機能概要
`random-os-fake-pocket-money-notifier`は、作業中にふいに“謎のOS公式・おこづかい支給通知”をデスクトップまたはターミナルに表示するSkillです。通知内容は「本日のおこづかい支給額：3円」「システムよりボーナス駄菓子券進呈」など、完全に架空の報酬を毎回ランダムで生成します。現実の残高は増えませんが、ちょっとした達成感やモチベーションアップを狙っています。特に単調な作業や集中力が切れそうなタイミングで、謎の報酬通知が気分転換を促します。

# 使い方
- 明示呼び出し: `/random-os-fake-pocket-money-notifier` または `/skill random-os-fake-pocket-money-notifier`
- 暗黙発動: 「おこづかい」「ボーナス」「報酬」「インセンティブ」などのワードを含む発話や、作業の区切り・リフレッシュタイミングで自動発火します。

# 出力例
```
[OS通知] 本日のおこづかい支給額：7円
[OS通知] システムよりボーナス駄菓子券を進呈しました
[OS通知] 今日の気まぐれ報酬：謎ポイント12pt
[OS通知] OS公式：特別サブレ1枚分を付与
[OS通知] 本日の幻の残高：5円増加しました
```

# 注意点
- 通知内容は完全に架空であり、実際の金銭や個人情報とは一切関係ありません。
- 通知頻度は設定可能ですが、迷惑にならないよう初期値は控えめです。
- ローカルファイルや履歴は保存されません。
- 本Skillはジョーク・気分転換用途のみにご利用ください。

# 参考資料
- [参考: references/design_notes.md](references/design_notes.md)
- [Python公式: notifications (plyer)](https://plyer.readthedocs.io/en/latest/)
- [OS通知API: Windows, macOS, Linux対応](https://pythonhosted.org/plyer/)
