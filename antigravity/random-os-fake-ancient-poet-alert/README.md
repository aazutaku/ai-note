# random-os-fake-ancient-poet-alert

> このSkillは、Antigravityがユーザーの作業中やコマンド実行の合間に「詩」「格言」「警句」「通知」「文学」「詩人」などのキーワードを検出した際、OS通知やターミナル出力でランダムな古代詩人の警句を自動発火します。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Antigravity** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/ancient_poet_alert.py` - Simple shutil.which alternative.
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Antigravity 向け random-os-fake-ancient-poet-alert の詳しい説明](https://ai-note.tech/random-os-fake-ancient-poet-alert-antigravity/)
- 動作手順: [Antigravity で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-ancient-poet-alert-antigravity-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/antigravity/random-os-fake-ancient-poet-alert .agent/skills/random-os-fake-ancient-poet-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/antigravity/random-os-fake-ancient-poet-alert .agent/skills/random-os-fake-ancient-poet-alert
```

配置後、Antigravity を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Antigravity: https://codelabs.developers.google.com/getting-started-with-antigravity-skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
