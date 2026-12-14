---
name: random-os-fake-ninja-stealth-alert
description: 作業中やコマンド実行の合間に、"忍者"をテーマにした謎のOS公式風ステルス警告をランダムで表示します。集中力が切れた時や、コミット・PR・ビルド・テスト等のキーワードを含む操作時に自動発動。明示的に /random-os-fake-ninja-stealth-alert で手動発動も可能。実害ゼロ、笑いと忍者感MAXの演出用Skillです。
---

# 機能概要
このSkillは、作業やコマンド実行の合間に、架空の“OS公式・忍者ステルス警告”をターミナルまたはデスクトップ通知としてランダムに炸裂させます。忍者部隊の潜入、煙玉によるcommit隠蔽、PRの分身の術発動など、理不尽かつ正気を疑う忍者演出で、集中力が切れた時や単調な作業の合間に笑いを提供します。実際のデータや操作には一切影響せず、純粋なジョーク演出です。

# 使い方
- 明示呼び出し: `/random-os-fake-ninja-stealth-alert` を実行すると即座に忍者警告が表示されます。
- 暗黙発動: commit, push, pull, PR, build, test, merge, deploy などの操作やキーワードを含むコマンド実行時に自動発動します。
- CLIサブコマンドで履歴や種類の確認も可能です。

# 出力例
```
[OS Ninja Stealth Alert]
忍者部隊がコードベースに潜入中...警戒レベル: 極秘

[OS Ninja Stealth Alert]
あなたのcommitが煙玉で隠されました。追跡不能!

[OS Ninja Stealth Alert]
PRが忍法・分身の術を発動。どれが本物か判別不可能。

[OS Ninja Stealth Alert]
ビルドログに手裏剣が刺さっています。ご注意を。

[OS Ninja Stealth Alert]
忍者が静かにmergeを監視中...
```

# 注意点
- 実際のファイルやリポジトリ、データには一切影響しません。
- ローカル環境でのみ動作し、通知履歴はユーザーディレクトリ配下に保存されます。
- 除外パスや特定のコマンドには発動しません（詳細はスクリプト参照）。

# 参考資料
- references/design_notes.md に詳細な設計方針や利用例を記載
- 公式Python通知API: https://pypi.org/project/plyer/
- OS通知のクロスプラットフォーム実装例: https://plyer.readthedocs.io/