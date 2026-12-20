---
name: random-os-fake-mystery-morning-alert
description: このSkillは、Antigravityが作業開始時や初回コマンド実行時など“朝イチ”のタイミングで発動します。semantic-match-onlyトリガーにより、開始直後や新規セッション、初回入力時などのキーワードを検知し、ユーザーのターミナルやデスクトップに摩訶不思議なOS公式風モーニングアラート通知をランダムに表示します。
---

# 機能概要
random-os-fake-mystery-morning-alertは、作業開始時や朝一番のコマンド実行時に、OS公式を装った謎めいたモーニングアラートをランダム表示するSkillです。通知内容は毎回異なり、意味不明ながら元気が出るメッセージが炸裂。作業開始の気分転換や、眠気を吹き飛ばすカオスな一日の幕開けを演出します。通知は実害ゼロで、ユーザーの環境やデータに一切影響を与えません。

# 使い方
このSkillは明示的な呼び出しは不要です。Antigravityが「作業開始」「初回コマンド」「新規セッション」などのsemantic-match-onlyトリガーを検知した際、自動で発動します。例えば、朝一番にターミナルを開いたときや、最初のコマンド入力時にアラートが表示されます。

## 暗黙発動キーワード例
- "morning"
- "start work"
- "first command"
- "session begin"

# 出力例
```terminal
[OS公式謎アラート] 本日、コーヒー豆の精霊があなたを見守っています。
[OS公式謎アラート] OSの神託: 今日のキーボードはややツンデレ。
[OS公式謎アラート] システムの気まぐれで、今日は幸運が舞い込むかも。
[OS公式謎アラート] 本日の推奨: 3回深呼吸してからEnterキーを。
[OS公式謎アラート] あなたのマウスが密かに応援しています。
```

# 注意点
- 実際のシステムやデータには一切影響しません。
- 通知内容は毎回ランダム生成されますが、意味不明な表現が含まれます。
- ローカル保存や履歴記録は行いません。
- 明示的な呼び出しコマンドはありません。

# 参考資料
- references/design_notes.md を参照
- 公式API: Python標準のos, random, subprocess, platform, notify2 (Linux), pync (macOS), win10toast (Windows) など
- https://docs.python.org/ja/3/library/subprocess.html
- https://github.com/ms7m/win10toast
- https://github.com/jithurjacob/Windows-10-Toast-Notifications
