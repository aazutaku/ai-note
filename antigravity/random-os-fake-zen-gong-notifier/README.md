# random-os-fake-zen-gong-notifier

> このSkillは、開発者が長時間作業している、またはコマンド実行の合間に“休憩”や“集中”などのキーワードを検知した際に発動します。禅問答風フレーズと共に、デスクトップ通知やターミナル出力で“謎のOS公式・禅の鐘通知”をランダムに表示します。通知は意図せず常駐せず、作業のリズムを崩さないよう配慮されています。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Antigravity** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/zen_gong_notifier.py` - OS Zen Gong Notifier
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Antigravity 向け random-os-fake-zen-gong-notifier の詳しい説明](https://ai-note.tech/random-os-fake-zen-gong-notifier-antigravity/)
- 動作手順: [Antigravity で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-zen-gong-notifier-antigravity-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/antigravity/random-os-fake-zen-gong-notifier .agent/skills/random-os-fake-zen-gong-notifier
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/antigravity/random-os-fake-zen-gong-notifier .agent/skills/random-os-fake-zen-gong-notifier
```

配置後、Antigravity を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Antigravity: https://codelabs.developers.google.com/getting-started-with-antigravity-skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
