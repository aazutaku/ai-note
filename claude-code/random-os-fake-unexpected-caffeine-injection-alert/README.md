# random-os-fake-unexpected-caffeine-injection-alert

> コマンド実行や作業中に“カフェイン注入警告”を予期せぬタイミングで表示し、やる気ブーストや注意喚起を演出します。明示呼び出し(/random-os-fake-unexpected-caffeine-injection-alert)や、作業・ビルド・待機・リフレッシュ・テンション・アラート等のキーワードを検知した際に発動します。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/caffeine_alert.py` - Random OS Fake Unexpected Caffeine Injection Alert
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-unexpected-caffeine-injection-alert の詳しい説明](https://ai-note.tech/random-os-fake-unexpected-caffeine-injection-alert-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-unexpected-caffeine-injection-alert-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-unexpected-caffeine-injection-alert .claude/skills/random-os-fake-unexpected-caffeine-injection-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-unexpected-caffeine-injection-alert .claude/skills/random-os-fake-unexpected-caffeine-injection-alert
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
