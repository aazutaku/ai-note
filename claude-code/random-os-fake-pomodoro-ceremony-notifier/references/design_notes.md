# 概要
このSkillは、ポモドーロタイマーの開始や中断の瞬間に、あえて意味不明かつ壮大な“OS公式通知”をランダム生成し、集中タイムの空気を一変させることを目的としています。通知内容は完全ネタ枠であり、実用性よりもチームや個人のリラックス・笑いを重視しています。

# 公式ドキュメント抜粋
- plyer: https://plyer.readthedocs.io/en/latest/
- notify-send (Linux): https://specifications.freedesktop.org/notification-spec/latest/
- win10toast: https://pypi.org/project/win10toast/

# 利用例
- チームの朝会や作業開始時に「/random-os-fake-pomodoro-ceremony-notifier start」を呼び出す
- 休憩や中断時に自動発火させて、場の雰囲気を和ませる
- ログ機能で過去の儀式通知を振り返り、カオスな履歴を楽しむ

# 注意点
- 通知APIの動作はOSやPython環境に依存します。plyer未導入時は標準通知コマンドやprintで代替
- ネタ通知のため、業務重要通知とは明確に区別してください

# 設計方針
- ユーザーが明示的に通知イベントを選べるCLI構成
- ログ・集計機能で振り返りも可能
- 依存パッケージがなくても最低限printで通知内容が確認できる柔軟設計