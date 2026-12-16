# random-os-fake-ai-summon-notification

> 作業中やコマンド実行の合間に“AI召喚通知”を定期またはランダムに表示し、ユーザーの集中や気分転換を促す演出Skill。triggerType: always/semantic。通知・演出・OS連携用途。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/ai_summon_notifier.py` - AI召喚通知スキル
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-ai-summon-notification の詳しい説明](https://ai-note.tech/random-os-fake-ai-summon-notification-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-ai-summon-notification-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-ai-summon-notification .claude/skills/random-os-fake-ai-summon-notification
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-ai-summon-notification .claude/skills/random-os-fake-ai-summon-notification
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
