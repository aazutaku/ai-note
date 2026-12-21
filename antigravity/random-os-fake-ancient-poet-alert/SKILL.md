---
name: random-os-fake-ancient-poet-alert
description: このSkillは、Antigravityがユーザーの作業中やコマンド実行の合間に「詩」「格言」「警句」「通知」「文学」「詩人」などのキーワードを検出した際、OS通知やターミナル出力でランダムな古代詩人の警句を自動発火します。
---

# 機能概要
random-os-fake-ancient-poet-alertは、あなたの作業環境に突如として“謎のOS公式・古代詩人の警句通知”をもたらすSkillです。日々のコーディングやターミナル操作の合間、意味深な詩文や格言がランダムに現れ、作業に文学的なカオスとユーモアを注入します。実用性は皆無ですが、OS通知やターミナル出力で詩人たちの言葉が現れることで、単調な作業時間に意外性と遊び心を与えます。

# 使い方
このSkillは明示的な呼び出しは不要です。Antigravityが「詩」「格言」「警句」「通知」「文学」「詩人」などのキーワードや、作業進行中の自然なタイミング（例: コマンド実行後、ビルド完了時、一定時間経過時）を検出すると自動的に発動します。OSの通知システム（Windows: Toast, macOS: AppleScript, Linux: notify-send）やターミナルに直接出力されます。

# 出力例
```
[OS通知]
詩聖・杜甫より一言: 「会当凌絶頂，一览众山小。」

[Terminal]
—— 古今東西の詩人があなたのコーディングを見守る ——
「春眠不觉晓，处处闻啼鸟。」

[OS通知]
謎の古代詩人: 「道阻且长，行则将至。」
```

# 注意点
- 通知内容は毎回ランダムで、同じ詩文が連続して表示されることはありません。
- OS通知機能はローカル環境の設定に依存します。通知が表示されない場合は、notify-sendやosascript等のコマンドが利用可能かご確認ください。
- ログや履歴はデフォルトでローカル保存されません。
- 実用性はありません。作業効率や生産性の向上は一切保証しません。

# 参考資料
詳細な設計方針や通知APIの使い方はreferences/design_notes.mdを参照してください。
- Windows Toast通知: https://docs.microsoft.com/en-us/windows/uwp/design/shell/tiles-and-notifications/send-local-toast
- Linux notify-send: https://specifications.freedesktop.org/notification-spec/latest/
- macOS AppleScript通知: https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html