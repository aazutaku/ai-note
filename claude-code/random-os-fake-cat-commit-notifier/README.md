# random-os-fake-cat-commit-notifier

> このSkillは、Gitでcommit操作が行われるたびに、毎回異なる“猫の鳴き声”をデスクトップ通知やターミナル出力で即時表示します。commitやpush、/random-os-fake-cat-commit-notifier 明示呼び出し時に発動します。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/cat_commit_notifier.py` - Git commit時に猫の鳴き声を通知するスクリプト
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-cat-commit-notifier の詳しい説明](https://ai-note.tech/random-os-fake-cat-commit-notifier-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-cat-commit-notifier-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-cat-commit-notifier .claude/skills/random-os-fake-cat-commit-notifier
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-cat-commit-notifier .claude/skills/random-os-fake-cat-commit-notifier
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
