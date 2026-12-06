# 概要
このSkillは、哲学者の語り口でOSやコマンド関連のジョーク通知を生成・発火することで、作業現場に知的な遊び心と刺激をもたらします。通知はデスクトップとターミナル両方に対応し、発動タイミングや頻度も柔軟に調整できます。

# 公式ドキュメント抜粋
- Python subprocess: https://docs.python.org/3/library/subprocess.html
- plyer通知: https://plyer.readthedocs.io/en/latest/
- win10toast: https://pypi.org/project/win10toast/

# 利用例
- コマンド実行後に自動発火させて現場の雰囲気を和ませる
- /skills menuから明示呼び出しでランダムな哲学的通知を楽しむ
- チームの朝会やイベントで“哲学的OS勅令”を演出

# 注意点
- 通知APIはOS依存のため、Linux/macOS/Windowsで挙動が異なる場合があります。
- ランダム生成のため内容が重複することがあります。
- ログ保存はメモリ上のみ。永続保存が必要な場合はリダイレクト等で対応してください。

# 設計方針
- 哲学者・通知文は拡張容易なリスト構造
- CLIサブコマンドで用途別に柔軟運用
- 失敗時はターミナル通知にフォールバック