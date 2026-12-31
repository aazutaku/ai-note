# random-os-fake-zen-gong-notifier

> このSkillは、コマンド実行の合間や作業中、または「休憩」「集中」「無心」などのキーワードが検出された際に、哲学的かつシュールな“禅の鐘”通知をランダムタイミングで発動します。通知内容は毎回異なり、開発空間に静寂と混乱をもたらします。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/zen_gong_notifier.py` - Play a system notification sound (if possible).
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-zen-gong-notifier の詳しい説明](https://ai-note.tech/random-os-fake-zen-gong-notifier-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-zen-gong-notifier-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-zen-gong-notifier .claude/skills/random-os-fake-zen-gong-notifier
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-zen-gong-notifier .claude/skills/random-os-fake-zen-gong-notifier
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
