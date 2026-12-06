---
name: random-os-fake-philosopher-decree
description: このSkillは、作業中・コマンド実行の合間・長時間のセッション時などに、哲学者風のOS通知を自動または明示的に発火します。triggerType: always/semantic-or-explicit。通知・演出・OS連携カテゴリ向け。
---

# 機能概要
random-os-fake-philosopher-decreeは、作業やコマンド実行の合間に“OSが哲学者になりきって発する謎の勅令”をデスクトップやターミナルに通知するエンタメ特化のSkillです。哲学者とOS用語を組み合わせたユニークな通知文が毎回ランダム生成され、開発現場に知的カオスや笑いをもたらします。長時間作業のリフレッシュや、チーム内の雰囲気作りにも最適です。

# 使い方
- 明示呼び出し（例）：`/random-os-fake-philosopher-decree` または `/skill random-os-fake-philosopher-decree`
- 暗黙発動キーワード例："長時間作業", "コマンド実行後", "セッション切り替え", "集中力低下", "タイムアウト発生" など、セマンティックな状況で自動発火。
- 通知頻度やタイミングはスクリプトの引数で調整可能です。

# 出力例
```
[哲学的OS通知] プラトン曰く：ファイルシステムはイデア界の影にすぎない。
[哲学的OS通知] ニーチェより：sudoは意志の力である。
[哲学的OS通知] カント曰く：今日のバグは現象界の産物なり。
[哲学的OS通知] ソクラテス曰く：Ctrl+Zは人生の一時停止である。
[哲学的OS通知] ハイデガーより：プロセスとは存在である。
```

# 注意点
- 通知内容はジョークです。実際のOSや哲学者の見解ではありません。
- ローカル環境でのみ通知が表示されます。リモート環境や通知API非対応端末では一部機能制限あり。
- 通知履歴は保存されません。必要に応じてログ出力を有効化してください。

# 参考資料
- references/design_notes.md 参照
- 公式API: https://docs.python.org/3/library/subprocess.html, https://pypi.org/project/plyer/ など