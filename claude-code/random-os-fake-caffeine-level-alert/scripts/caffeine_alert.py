import sys
import argparse
import random
import time
import platform
import subprocess
from datetime import datetime, timedelta
try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

ALERT_MESSAGES = [
    "警告: あなたの血中カフェイン濃度が枯渇寸前です！推定残量: {mg}mg (コーヒー{cups:.1f}杯分)",
    "推定: 現在の集中力はコーヒー{cups:.1f}杯分。補給を推奨します。",
    "謎のOS公式: 眠気検出。カフェインレベル: {percent}% (要注意)",
    "ALERT: カフェイン依存度が危険域に到達しました。",
    "推定: 最終摂取から{hours}時間経過。カフェイン残量: {cups:.1f}杯分",
    "注意: 集中力が低下中。カフェイン推定値: {mg}mg",
    "警告: コーヒーブレイク未実施。カフェイン残量: {cups:.2f}杯分",
    "推定: あなたの作業効率は現在{percent}%です。カフェイン摂取を検討してください。",
    "OS通知: カフェインレベルが危険域。推定残量: {mg}mg",
    "ALERT: 眠気指数が上昇中。カフェイン推定: {cups:.1f}杯分"
]

TERMINAL_PREFIX = "[Terminal] "
OS_PREFIX = "[OS通知] "


def random_caffeine_status():
    mg = random.randint(0, 120)  # 0-120mg
    cups = mg / 90 + random.uniform(-0.2, 0.2)
    percent = random.randint(2, 99)
    hours = random.randint(1, 7)
    return {
        'mg': mg,
        'cups': max(0, cups),
        'percent': percent,
        'hours': hours
    }


def choose_message():
    status = random_caffeine_status()
    msg_template = random.choice(ALERT_MESSAGES)
    return msg_template.format(**status)


def send_os_notification(title, message):
    system = platform.system()
    if PLYER_AVAILABLE:
        try:
            notification.notify(title=title, message=message, timeout=5)
            return True
        except Exception as e:
            pass
    # Fallback to notify-send (Linux)
    if system == 'Linux':
        try:
            subprocess.run(['notify-send', title, message], check=True)
            return True
        except Exception:
            pass
    # macOS: use osascript
    if system == 'Darwin':
        try:
            script = f'display notification "{message}" with title "{title}"'
            subprocess.run(['osascript', '-e', script], check=True)
            return True
        except Exception:
            pass
    # Windows fallback: print only
    return False


def print_terminal_alert(message):
    print(f"{TERMINAL_PREFIX}{message}")


def random_alert(os_notify=True, terminal_notify=True):
    message = choose_message()
    title = "カフェイン警告"
    if os_notify:
        notified = send_os_notification(title, message)
        if notified:
            print(f"{OS_PREFIX}{message}")
    if terminal_notify:
        print_terminal_alert(message)


def alert_loop(interval=600, count=3, os_notify=True, terminal_notify=True):
    for i in range(count):
        random_alert(os_notify=os_notify, terminal_notify=terminal_notify)
        if i < count - 1:
            time.sleep(interval)


def list_sample_alerts(n=5):
    for _ in range(n):
        msg = choose_message()
        print(f"{OS_PREFIX}{msg}")
        print(f"{TERMINAL_PREFIX}{msg}")


def main():
    parser = argparse.ArgumentParser(description="Random OS Fake Caffeine Level Alert")
    subparsers = parser.add_subparsers(dest='command', required=False)

    parser_alert = subparsers.add_parser('alert', help='1回だけカフェイン警告を表示')
    parser_alert.add_argument('--no-os', action='store_true', help='OS通知を無効化')
    parser_alert.add_argument('--no-terminal', action='store_true', help='ターミナル出力を無効化')

    parser_loop = subparsers.add_parser('loop', help='一定間隔で複数回警告')
    parser_loop.add_argument('--interval', type=int, default=600, help='警告間隔(秒)')
    parser_loop.add_argument('--count', type=int, default=3, help='警告回数')
    parser_loop.add_argument('--no-os', action='store_true', help='OS通知を無効化')
    parser_loop.add_argument('--no-terminal', action='store_true', help='ターミナル出力を無効化')

    parser_list = subparsers.add_parser('list', help='サンプル警告を複数表示')
    parser_list.add_argument('--n', type=int, default=5, help='表示数')

    args = parser.parse_args()
    if args.command == 'alert' or args.command is None:
        random_alert(os_notify=not args.no_os, terminal_notify=not args.no_terminal)
    elif args.command == 'loop':
        alert_loop(interval=args.interval, count=args.count, os_notify=not args.no_os, terminal_notify=not args.no_terminal)
    elif args.command == 'list':
        list_sample_alerts(n=args.n)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
