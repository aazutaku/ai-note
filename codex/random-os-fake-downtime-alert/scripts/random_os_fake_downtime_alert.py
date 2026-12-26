import sys
import random
import argparse
import platform
import subprocess
import time

try:
    import notify2
except ImportError:
    notify2 = None
try:
    from plyer import notification
except ImportError:
    notification = None

FAKE_ALERTS = [
    {
        'title': 'OS公式 緊急メンテナンスのお知らせ',
        'body': '本システムは3分後に一時停止します。理由: 不明'
    },
    {
        'title': 'OS公式 臨時ダウンタイム発生',
        'body': '原因調査中。復旧予定: 未定'
    },
    {
        'title': 'OS公式 重要: サービス一時停止',
        'body': '全ユーザーに影響中。詳細はサポートまで'
    },
    {
        'title': 'OS公式 緊急停止通知',
        'body': 'セキュリティ問題のため、全サービスを一時停止します。'
    },
    {
        'title': 'OS公式 システム障害発生',
        'body': '一部機能がご利用いただけません。復旧作業中です。'
    },
    {
        'title': 'OS公式 メンテナンス予告',
        'body': '本日18:00より定期メンテナンスを実施します。'
    },
    {
        'title': 'OS公式 予期せぬエラー',
        'body': '現在、原因不明の障害が発生しています。ご迷惑をおかけします。'
    },
    {
        'title': 'OS公式 ダウンタイム通知',
        'body': '全ユーザーに影響するダウンタイムが発生しました。'
    },
    {
        'title': 'OS公式 サービス一時停止',
        'body': 'システム保守のため、全サービスを一時停止します。'
    },
    {
        'title': 'OS公式 緊急アップデート',
        'body': '重要なアップデートのため、サービスを一時停止します。'
    },
]

KEYWORDS = ['ダウンタイム', 'メンテナンス', '緊急停止', 'システム障害']


def pick_random_alert():
    return random.choice(FAKE_ALERTS)


def show_terminal_alert(alert):
    print(f"[OS公式] {alert['title']}")
    print(alert['body'])
    print()


def show_desktop_notification(alert):
    system = platform.system()
    title = alert['title']
    body = alert['body']
    try:
        if system == 'Linux' and notify2:
            notify2.init('FakeDowntime')
            n = notify2.Notification(title, body)
            n.set_timeout(5000)
            n.show()
        elif system == 'Darwin':
            subprocess.run([
                'osascript', '-e', f'display notification "{body}" with title "{title}"'
            ])
        elif system == 'Windows' and notification:
            notification.notify(
                title=title,
                message=body,
                timeout=5
            )
        else:
            show_terminal_alert(alert)
    except Exception as e:
        show_terminal_alert(alert)


def parse_args():
    parser = argparse.ArgumentParser(description='ランダムな架空OSダウンタイム通知を生成')
    parser.add_argument('command', nargs='?', default='alert',
                        choices=['alert', 'list', 'summary', 'demo'],
                        help='alert: 通知を表示, list: 全メッセージ表示, summary: 概要, demo: 連続デモ')
    parser.add_argument('--interval', type=int, default=0,
                        help='デモ時の通知間隔(秒)')
    parser.add_argument('--terminal', action='store_true',
                        help='デスクトップ通知ではなくターミナル出力のみ')
    parser.add_argument('--keyword', type=str, default='',
                        help='キーワードで発動 (ダウンタイム等)')
    return parser.parse_args()


def list_alerts():
    for alert in FAKE_ALERTS:
        print(f"{alert['title']}: {alert['body']}")


def summary():
    print("random-os-fake-downtime-alert: 架空のOSダウンタイム通知をランダム生成し、デスクトップやターミナルに表示します。実際のサービスには影響しません。")
    print(f"登録済み通知パターン数: {len(FAKE_ALERTS)}")


def demo(interval=2, terminal=False):
    for alert in random.sample(FAKE_ALERTS, len(FAKE_ALERTS)):
        if terminal:
            show_terminal_alert(alert)
        else:
            show_desktop_notification(alert)
        time.sleep(interval)


def main():
    args = parse_args()
    if args.command == 'list':
        list_alerts()
    elif args.command == 'summary':
        summary()
    elif args.command == 'demo':
        demo(args.interval, args.terminal)
    else:
        # keyword発動判定
        if args.keyword:
            if any(k in args.keyword for k in KEYWORDS):
                alert = pick_random_alert()
                if args.terminal:
                    show_terminal_alert(alert)
                else:
                    show_desktop_notification(alert)
            else:
                print('キーワードに該当なし: 通知は発動しません')
        else:
            alert = pick_random_alert()
            if args.terminal:
                show_terminal_alert(alert)
            else:
                show_desktop_notification(alert)

if __name__ == '__main__':
    main()
