# random-os-fake-legendary-clipboard-alert

> コピペ、クリップボード、コピー、Ctrl+C、貼り付け、ペーストなどの操作や、それに類する作業履歴が認識された際に、AntigravityがこのSkillを発動してください。特に日常的なコピペ作業の合間や、OS連携/通知演出が求められる場面で効果的です。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Antigravity** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/legendary_clipboard_alert.py` - 伝説のクリップボード通知スキル
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Antigravity 向け random-os-fake-legendary-clipboard-alert の詳しい説明](https://ai-note.tech/random-os-fake-legendary-clipboard-alert-antigravity/)
- 動作手順: [Antigravity で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-legendary-clipboard-alert-antigravity-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/antigravity/random-os-fake-legendary-clipboard-alert .agent/skills/random-os-fake-legendary-clipboard-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/antigravity/random-os-fake-legendary-clipboard-alert .agent/skills/random-os-fake-legendary-clipboard-alert
```

配置後、Antigravity を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Antigravity: https://codelabs.developers.google.com/getting-started-with-antigravity-skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
