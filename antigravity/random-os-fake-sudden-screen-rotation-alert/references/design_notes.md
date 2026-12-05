# 概要
このSkillは、開発現場にユーモアをもたらすことを目的とし、現実には起こり得ない“OS公式画面回転警告”をランダムに通知します。通知内容は完全にジョークであり、実際のシステム状態やディスプレイには一切影響を与えません。

# 公式ドキュメント抜粋
Linuxでは`notify-send`、macOSでは`osascript`のNotification APIを利用しています。詳細は[Freedesktop Notification Spec](https://specifications.freedesktop.org/notification-spec/latest/)や[Python subprocess公式](https://docs.python.org/ja/3/library/subprocess.html)を参照してください。

# 利用例
長時間のコーディングや作業の合間に、突然ユーモラスな警告が表示されることで、チームの雰囲気が和らいだり、話題のきっかけになります。Slackやチャットでの画面共有時にも盛り上がります。

# 注意点
本Skillは通知のみを行い、物理的な画面回転やシステム設定の変更は絶対に行いません。通知内容が誤解を招かないよう十分配慮していますが、運用環境のポリシーに合わせてご利用ください。

# 設計方針
シンプルな構成でクロスプラットフォーム対応を重視し、ログ機能や履歴サマリも備えています。通知内容は随時追加・カスタマイズ可能です。