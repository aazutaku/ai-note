# 概要
このSkillは、Gitのcommit操作をトリガーにして、開発現場に遊び心をもたらすために設計されました。通知は完全にランダムな猫の鳴き声で、作業のリズムに小さな変化を与えます。

# 公式ドキュメント抜粋
- notify2: https://pypi.org/project/notify2/
- Git hooks: https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks

# 利用例
- 開発チームでの息抜きや、ペアプロ時のアイスブレイクに。
- 長時間作業時の集中力維持や、コミュニケーションのきっかけ作りに。

# 注意点
- 本Skillはジョーク用途のため、本番リポジトリやCI/CD環境には導入しないでください。
- OSごとに通知方法が異なります。Linuxはnotify2、macOSはosascript経由、Windowsはwin10toastを利用します。

# 設計方針
- commitごとに鳴き声が変化することで、単調な作業を和らげる。
- ログ機能で過去の鳴き声を確認・集計可能。
- 依存モジュールが未導入の場合でもターミナル出力で動作。
