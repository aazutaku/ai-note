# random-os-fake-zen-gong-notifier

> このSkillは、開発作業の合間やコマンド実行後など、"休憩" "集中" "無心" "リセット" "雑念" などのキーワードや明示的な呼び出し(/random-os-fake-zen-gong-notifier)時に発動します。作業環境に禅の鐘と共にランダムな禅フレーズを通知し、静寂と混乱をお届けします。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/zen_gong_notifier.py` - OS公式 禅の鐘通知 (random-os-fake-zen-gong-notifier)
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
