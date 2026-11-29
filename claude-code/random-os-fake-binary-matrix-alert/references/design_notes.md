# 概要
このSkillは、日常の作業や開発現場に、突然サイバーSF的な“バイナリマトリックス警告”を無害に演出するために設計されています。警告内容とアスキーアートは毎回ランダム生成され、飽きのこない演出を目指しました。

# 公式ドキュメント抜粋
- Python random: https://docs.python.org/ja/3/library/random.html
- argparse: https://docs.python.org/ja/3/library/argparse.html

# 利用例
- ターミナルで `python random_os_fake_binary_matrix_alert.py alert` を実行
- `/random-os-fake-binary-matrix-alert` Skill呼び出しで即座に警告演出
- 暗黙発動キーワードが会話やコードに登場した際の自動発動

# 注意点
- 実際のシステムやファイルには一切影響しません
- CIやテストなど特定環境では自動的に発動を抑制します

# 設計方針
- 毎回異なる警告文・アスキーアートでサプライズ性を重視
- 本番環境や重要な作業を妨害しない安全設計
- シンプルなCLIサブコマンドでカスタマイズ性も確保