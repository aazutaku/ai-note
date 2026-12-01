# os-fake-celebrity-birthday-notifier

> 作業やコーディング中に“誕生日”や“有名人”などのキーワードが含まれる会話やログが現れた際、AntigravityはこのSkillを発動し、架空または謎の有名人の誕生日通知をランダムに表示します。通知は予想不能な内容で、作業の合間に現実感を揺さぶる演出を提供します。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Antigravity** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/fake_celebrity_birthday_notifier.py` - 謎の有名人の誕生日をランダムに通知するスキル
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Antigravity 向け os-fake-celebrity-birthday-notifier の詳しい説明](https://ai-note.tech/os-fake-celebrity-birthday-notifier-antigravity/)
- 動作手順: [Antigravity で実際に動かす手順と検証](https://ai-note.tech/os-fake-celebrity-birthday-notifier-antigravity-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/antigravity/os-fake-celebrity-birthday-notifier .agent/skills/os-fake-celebrity-birthday-notifier
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/antigravity/os-fake-celebrity-birthday-notifier .agent/skills/os-fake-celebrity-birthday-notifier
```

配置後、Antigravity を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Antigravity: https://codelabs.developers.google.com/getting-started-with-antigravity-skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
