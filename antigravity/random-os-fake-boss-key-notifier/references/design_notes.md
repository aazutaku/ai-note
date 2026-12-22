# 概要
このSkillは、作業中に“上司が来た”などの緊急時に即座に画面をカバーするためのフェイク通知ウィンドウを表示します。Tkinterを用いて軽量かつOS非依存で実装し、実際の業務ダッシュボード風のネタ通知をランダム生成します。

# 公式ドキュメント抜粋
TkinterはPython標準ライブラリのGUIツールキットであり、クロスプラットフォームで簡易なウィンドウ表示が可能です。
- https://docs.python.org/ja/3/library/tkinter.html

# 利用例
- コマンド: `python fake_boss_key.py notify` で即座にフェイク通知を表示
- `python fake_boss_key.py list` で過去の通知履歴を確認可能
- `python fake_boss_key.py summary` で通知件数や最新通知を要約

# 注意点
- 本Skillはジョーク用途であり、実際の業務通知やセキュリティカバーには非対応です。
- ログはローカルファイル (fake_boss_key.log) のみ保存されます。

# 設計方針
- 軽量・高速な即時表示を重視し、Tkinterのみで完結
- 通知内容は完全ランダム生成・業務実態とは無関係
- ログ機能で履歴確認やデモ利用も可能