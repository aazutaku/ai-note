# 概要
このSkillは、開発者の作業空間に現実離れした行政手続きジョーク通知を提供し、思考のリセットや現実逃避のきっかけを演出します。plyerの通知APIを利用し、クロスプラットフォームな通知体験を実現しています。

# 公式ドキュメント抜粋
- [plyer通知API公式](https://plyer.readthedocs.io/en/latest/): Pythonからデスクトップ通知を送るためのクロスプラットフォームAPI。

# 利用例
- ターミナルで `python random_os_bureaucratic_alert.py` を実行すると、毎回異なるお役所ジョーク通知が表示されます。
- `python random_os_bureaucratic_alert.py log --no-notify` で通知せずにログ出力のみも可能。
- `python random_os_bureaucratic_alert.py list --count 5` で過去の通知履歴を確認できます。

# 注意点
- plyerがインストールされていない場合はターミナル出力のみとなります。
- 通知内容は完全なフィクションであり、実際のOS運用や業務には一切関係ありません。
- ログファイルはカレントディレクトリに生成されます。

# 設計方針
- 明示的な環境構築を不要とし、スクリプト単体で即動作する設計。
- 通知内容の多様性と毎回の“カオス感”を重視。
- ログ・履歴・サマリー機能で遊び心と実用性を両立。