# os-fake-celebrity-birthday-notifier

> 作業中やコマンド実行時に、Codexが“謎のOS公式・有名人の誕生日”を突発的に通知したい場合に発動。通知・演出・OS連携のキーワードや /skills menu, os-fake-celebrity-birthday-notifier 明示呼び出し時も発動。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Codex** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/notifier.py` - 謎のOS有名人誕生日通知スクリプト
- `references/reference.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Codex 向け os-fake-celebrity-birthday-notifier の詳しい説明](https://ai-note.tech/os-fake-celebrity-birthday-notifier-codex/)
- 動作手順: [Codex で実際に動かす手順と検証](https://ai-note.tech/os-fake-celebrity-birthday-notifier-codex-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/codex/os-fake-celebrity-birthday-notifier .agents/skills/os-fake-celebrity-birthday-notifier
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/codex/os-fake-celebrity-birthday-notifier .agents/skills/os-fake-celebrity-birthday-notifier
```

配置後、Codex を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Codex: https://developers.openai.com/codex/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
