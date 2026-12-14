# 概要
このSkillは、作業効率や集中力が切れたタイミングで「忍者」テーマの架空OS警告をランダム表示し、ユーザーに笑いとリフレッシュを提供します。実際の操作やデータには一切影響しません。

# 公式ドキュメント抜粋
通知部分は plyer (https://plyer.readthedocs.io/) のクロスプラットフォームAPIを利用し、Windows/Mac/Linuxで動作します。plyer未導入環境ではprint出力にフォールバックします。

# 利用例
- 明示的に `python ninja_stealth_alert.py alert` で即発動
- `git commit` や `npm run build` など、キーワードを含むコマンド実行時に自動発動
- `python ninja_stealth_alert.py list` で過去の忍者警告履歴を確認

# 注意点
- 通知履歴はホームディレクトリの `.ninja_stealth_alert_history.json` に保存されます
- 実際のリポジトリやファイルには一切変更を加えません

# 設計方針
- ジョーク性と安全性を最優先し、実害ゼロを徹底
- OS通知APIのみを利用し、外部副作用やデータ損失を絶対に起こさない
- ランダム性と忍者らしい理不尽感を演出するメッセージ群を厳選