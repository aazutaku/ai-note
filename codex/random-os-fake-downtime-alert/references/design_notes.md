# 概要
このSkillは、実際のOSやサービスのダウンタイムには一切影響せず、完全に架空の通知を生成することで、作業空間にユーモアや非日常感を演出することを目的としています。

# 公式ドキュメント抜粋
- Python標準ライブラリ: argparse, random, platform, subprocess
- [notify2](https://pypi.org/project/notify2/) (Linuxデスクトップ通知)
- [plyer](https://plyer.readthedocs.io/en/latest/) (クロスプラットフォーム通知)

# 利用例
- チームのSlackやZoom画面共有中に、突然“OS公式ダウンタイム”を発動して話題作り
- 長時間の作業やハッカソンの合間に、集中を和らげるネタとして
- CLIから`python random_os_fake_downtime_alert.py --demo`で全種類を順に表示

# 注意点
- 通知内容は完全に架空であり、実際のシステムには影響しません
- 誤解を避けるため、業務用システムや生産環境では利用に注意してください

# 設計方針
- 実在APIと標準ライブラリのみ利用し、依存性を最小限に
- 通知は即時閉じられ、履歴や副作用を残さない設計
- ユーザーが明示的に呼び出すか、キーワード検知時のみ発動