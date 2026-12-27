---
name: random-os-fake-commit-fortune-teller
description: Gitでコミット時に、毎回異なる“謎のOS公式・コミット占い通知”をターミナルや通知領域に表示したいときに発動。commit, fortune, 運勢, 通知, ランダム, ジョークなどのキーワードや、/random-os-fake-commit-fortune-teller 明示呼び出しで有効。
---

# 機能概要
このSkillは、Gitでコミットするたびに「謎のOS公式・コミット占い通知」をターミナルやデスクトップ通知で爆誕させます。運勢は毎回ランダムで「大吉（動作安定）」や「凶（バグ召喚）」など多彩。さらに意味不明なラッキーアイテムや開運プログラミング言語、謎のコードスニペットも混ざるため、開発現場の空気を強制的にゆるくします。まじめなデプロイ環境では絶対に使えないカオス仕様で、コミット作業に一喜一憂のエンタメ要素を加えます。

# 使い方
- 明示呼び出し: `/random-os-fake-commit-fortune-teller`
- 暗黙発動: commit, fortune, 運勢, 通知, ランダム, joke などのキーワードや、Gitコミット操作時に自動発動（semantic-or-explicitトリガー）
- コミット時にスクリプトをGitフック(pre-commit/post-commit)に登録、またはCLIから直接実行

# 出力例
```
=== OS公式コミット占い ===
本日の運勢: 小吉（やや安定）
ラッキーアイテム: USB扇風機
開運言語: Rust
謎の開運コード:
  fn main() { println!("運気UP!"); }
一言: 今日のバグは明日の糧
=========================
```

# 注意点
- 本Skillはジョーク用途のみ。生産・本番環境での使用は非推奨
- 通知はローカル環境のみ。設定次第でデスクトップ通知も可
- 除外パス: .gitignoreや特定ディレクトリでの発動抑止可
- ログはローカルに保存され、個人情報やコミット内容は外部送信しません

# 参考資料
- [fortune(6) Linux man page](https://man7.org/linux/man-pages/man6/fortune.6.html)
- [notify2 Python通知ライブラリ](https://pypi.org/project/notify2/)
- references/design_notes.md も参照