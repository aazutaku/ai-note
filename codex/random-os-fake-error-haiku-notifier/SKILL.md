---
name: random-os-fake-error-haiku-notifier
description: コマンド実行や作業中に、シュールで詩的な五七五形式の“偽OSエラーハイク”をランダム生成し、デスクトップ通知やターミナル出力で表示したい場合に発動します。triggerType: semantic-or-explicit、キーワード: error, fail, bug, 俳句, notification。
---

# 機能概要
このSkillは、日々の作業やコマンド実行の合間に、謎のOS公式を装った“エラーハイク”をランダム生成・通知します。内容は毎回異なる五七五の俳句形式で、バグや失敗を文学的・詩的に昇華。シュールなエラー通知が、作業空間を一瞬で詩的カオスに変え、気分転換やチームの話題作りにも最適です。

# 使い方
- 明示呼び出し: `/skills random-os-fake-error-haiku-notifier` または `$random-os-fake-error-haiku-notifier`
- 暗黙発動: "error", "fail", "バグ", "俳句", "notification" などのキーワードを含むコマンド実行時や、定期的なタイミングで自動発火
- CLIサブコマンド: `python haiku_notifier.py notify` で即時通知、`python haiku_notifier.py list` で過去のハイク一覧

# 出力例
```
[OS Error Haiku]
桜散る    ファイル消えたり    存在せず

[OS Error Haiku]
春眠中    タスク落ちたり    起き上がれず

[OS Error Haiku]
青空に    メモリ流れて    帰らない
```

# 注意点
- 本Skillは実際のエラー検知や修復は行いません
- 通知はローカル環境の通知API (notify-send, plyer等) を利用
- 生成された俳句は`haiku_log.txt`に保存されます
- 除外パス: サーバー環境など通知APIが使えない場合はターミナル出力のみ

# 参考資料
- [references/design_notes.md](references/design_notes.md) 設計方針・利用例
- [Python公式 plyer通知API](https://github.com/kivy/plyer)