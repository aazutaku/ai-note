# random-os-fake-bureaucratic-procedure-alert

> コマンド実行や作業の合間に“申請書提出”や“謎の承認フロー”など現実離れしたお役所手続きジョーク通知を毎回ランダムで表示。terminal/desktop演出や現実逃避、思考リセット用途に適用。通知・演出・OS連携などのキーワードで発動。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Antigravity** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/random_os_bureaucratic_alert.py` - Random OS Bureaucratic Procedure Alert Skill
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Antigravity 向け random-os-fake-bureaucratic-procedure-alert の詳しい説明](https://ai-note.tech/random-os-fake-bureaucratic-procedure-alert-antigravity/)
- 動作手順: [Antigravity で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-bureaucratic-procedure-alert-antigravity-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/antigravity/random-os-fake-bureaucratic-procedure-alert .agent/skills/random-os-fake-bureaucratic-procedure-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/antigravity/random-os-fake-bureaucratic-procedure-alert .agent/skills/random-os-fake-bureaucratic-procedure-alert
```

配置後、Antigravity を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Antigravity: https://codelabs.developers.google.com/getting-started-with-antigravity-skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
