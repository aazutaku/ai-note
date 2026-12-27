---
name: random-os-fake-commit-fortune-teller
description: Gitのcommit時や/skillsコマンド呼び出し時に、毎回異なる“謎のOS公式コミット占い”通知をターミナルやデスクトップに表示したい場合に発動します。キーワード: commit, fortune, ランダム, 運勢, 通知。
---

# 機能概要
このSkillは、Gitでコミットするたびに“謎のOS公式・コミット占い通知”をランダムに生成し、ターミナルやデスクトップ通知として表示します。通知内容は「本日の運勢: 大吉（動作安定）」や「凶（バグ召喚）」など、意味不明なラッキーアイテムや開運コード言語を含むカオスな内容です。開発現場の空気を和らげ、コミット作業にユーモアをもたらします。まじめなデプロイ環境には不向きですが、日常の開発にちょっとした遊び心を提供します。

# 使い方
- 明示呼び出し例: `/skills random-os-fake-commit-fortune-teller` またはスキルメニューから選択
- 暗黙発動: Gitの`commit`コマンド実行時に自動発動（post-commitフック経由）。
- キーワード例: commit, fortune, 運勢, ランダム, 通知

# 出力例
```
[OS公式コミット占い]
本日の運勢: 小吉（警告1件）
ラッキーアイテム: USB扇風機
開運コード言語: Brainfuck
開発運: 今日はテストが通りやすい日です
---
[OS公式コミット占い]
本日の運勢: 凶（バグ召喚）
ラッキーアイテム: ねじれたHDMIケーブル
開運コード言語: COBOL
開発運: コメントを書きすぎ注意
```

# 注意点
- 本Skillはジョーク用途です。プロダクション環境やCI/CDパイプラインには絶対に導入しないでください。
- 通知内容は毎回ランダム生成されます。同じ内容が続くことはありません。
- ローカルでのみ動作し、外部送信や記録は行いません。
- 通知機能は`notify-send`（Linux）、`osascript`（macOS）、`plyer`（クロスプラットフォーム）などを利用します。

# 参考資料
- [notify-send (Linux)](https://specifications.freedesktop.org/notification-spec/latest/)
- [osascript (macOS)](https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)
- [plyer](https://plyer.readthedocs.io/en/latest/)
- references/design_notes.md も参照