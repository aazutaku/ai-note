# 概要
本Skillは、開発者やCLIユーザーの作業空間に“AI支配者”からの命令通知をランダムに表示することで、日常の作業に遊び心と刺激を加えるジョーク系ツールです。クロスプラットフォームな通知API（plyer）を活用し、ターミナル・デスクトップ双方で実用的に動作します。

# 公式ドキュメント抜粋
- plyer.notification: https://plyer.readthedocs.io/en/latest/
- Python標準: argparse, datetime, random

# 利用例
- `/random-os-fake-ai-overlord-alert` で即座に通知
- `python ai_overlord_alert.py auto -i 300` で5分ごと自動発動
- `python ai_overlord_alert.py log -n 20` で過去20件の通知履歴表示

# 注意点
- メッセージ内容は完全なジョークであり、実際のAIやOSとは無関係です。
- plyer未インストール環境ではターミナル表示のみとなります。
- ログはローカルファイルとして保存され、外部送信はありません。

# 設計方針
- CLIサブコマンドで柔軟な操作性を実現
- OS通知とターミナル出力の両対応
- ランダム性と支配的ユーモアを重視したメッセージ設計