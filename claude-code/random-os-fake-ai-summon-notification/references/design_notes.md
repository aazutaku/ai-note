# 概要
このSkillは、作業やコマンド実行時に“AI召喚通知”をランダムに表示し、気分転換や話題作りを目的としたジョーク演出を提供します。通知内容は毎回異なり、履歴管理や手動発動も可能です。

# 公式ドキュメント抜粋
- [plyer通知API](https://plyer.readthedocs.io/en/latest/): クロスプラットフォームなデスクトップ通知を実現。
- [argparse](https://docs.python.org/3/library/argparse.html): CLIサブコマンド実装に利用。

# 利用例
- `/random-os-fake-ai-summon-notification` コマンドや、`python ai_summon_notifier.py notify` で即時通知。
- `loop` サブコマンドで、作業中に定期またはランダム間隔で通知を自動表示。
- `list` で通知履歴確認、`clear` で履歴削除。

# 注意点
- 実際のAI機能やOS制御は行いません。
- plyer未導入環境ではターミナル表示のみ。
- 通知内容はローカルにのみ保存され、外部送信はありません。

# 設計方針
- 実害ゼロ・環境破壊ゼロを徹底。
- OSやPython環境の違いを吸収するため、通知APIはplyerを優先使用。
- 履歴管理・CLIサブコマンドによる柔軟な運用を重視。