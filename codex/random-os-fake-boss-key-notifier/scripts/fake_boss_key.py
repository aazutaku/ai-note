import sys
import random
import time
import platform
import argparse
import subprocess
import threading

FAKE_TITLES = [
    "経営会議ダッシュボード",
    "AI進捗レポート",
    "DX推進本部",
    "セキュリティ監査",
    "業務最適化AI",
    "OS公式通知",
    "人事評価速報",
    "システム監査ログ",
    "業務効率化推進会議",
    "経営指標速報"
]

FAKE_BODIES = [
    "重要指標が更新されました",
    "最新AI業務進捗を確認してください",
    "DX推進会議のレポートが届きました",
    "システム監査ログが生成されました",
    "パフォーマンスダッシュボードを更新しました",
    "人事評価用ダッシュボードが閲覧されました",
    "セキュリティ警告: 新規アクティビティ検出",
    "経営会議用グラフを生成しています",
    "AI業務進捗レポートをダウンロード中",
    "重要な業務通知が届いています"
]


def get_random_notification():
    title = random.choice(FAKE_TITLES)
    body = random.choice(FAKE_BODIES)
    return f"[{title}] {body}"


def notify_windows(title, body):
    try:
        import win10toast
        toaster = win10toast.ToastNotifier()
        toaster.show_toast(title, body, duration=5, threaded=True)
    except ImportError:
        # fallback: powershell
        cmd = [
            "powershell",
            "-Command",
            f"[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime];"
            f"$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02);"
            f"$textNodes = $template.GetElementsByTagName('text');"
            f"$textNodes.Item(0).AppendChild($template.CreateTextNode('{title}')) > $null;"
            f"$textNodes.Item(1).AppendChild($template.CreateTextNode('{body}')) > $null;"
            f"$toast = [Windows.UI.Notifications.ToastNotification]::new($template);"
            f"[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('FakeBossKey').Show($toast);"
        ]
        subprocess.Popen(cmd, shell=True)


def notify_mac(title, body):
    try:
        subprocess.run([
            'osascript',
            '-e', f'display notification "{body}" with title "{title}"'
        ], check=True)
    except Exception as e:
        print(f"[通知エラー] {e}")


def notify_linux(title, body):
    try:
        subprocess.run([
            'notify-send', title, body
        ], check=True)
    except Exception as e:
        print(f"[通知エラー] {e}")


def notify(title, body):
    os_name = platform.system()
    if os_name == "Windows":
        notify_windows(title, body)
    elif os_name == "Darwin":
        notify_mac(title, body)
    elif os_name == "Linux":
        notify_linux(title, body)
    else:
        print(f"[{title}] {body}")


def notify_random():
    notif = get_random_notification()
    if notif.startswith("["):
        end = notif.find("]")
        title = notif[1:end]
        body = notif[end+2:]
    else:
        title = "OS公式通知"
        body = notif
    notify(title, body)


def notify_loop(count=5, interval=2):
    for _ in range(count):
        notify_random()
        time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description="Fake Boss Key Notifier: 緊急時に業務風フェイク通知を表示")
    subparsers = parser.add_subparsers(dest="command")

    parser_notify = subparsers.add_parser('notify', help='1回だけフェイク通知を表示')
    parser_loop = subparsers.add_parser('loop', help='複数回ランダム通知を表示')
    parser_loop.add_argument('--count', type=int, default=5, help='通知回数 (デフォルト:5)')
    parser_loop.add_argument('--interval', type=float, default=2, help='通知間隔秒 (デフォルト:2)')
    parser_list = subparsers.add_parser('list', help='通知タイトルと内容の一覧を表示')

    args = parser.parse_args()

    if args.command == 'notify':
        notify_random()
    elif args.command == 'loop':
        notify_loop(count=args.count, interval=args.interval)
    elif args.command == 'list':
        print("=== フェイク通知タイトル一覧 ===")
        for t in FAKE_TITLES:
            print(f"- {t}")
        print("\n=== フェイク通知内容一覧 ===")
        for b in FAKE_BODIES:
            print(f"- {b}")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
