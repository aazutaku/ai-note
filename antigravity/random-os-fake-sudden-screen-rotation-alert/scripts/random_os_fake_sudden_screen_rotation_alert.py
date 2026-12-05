import sys
import os
import random
import time
import argparse
import platform
import subprocess
from datetime import datetime

ROTATION_ALERTS = [
    "警告：90度回転モード突入まで残り2分",
    "OSが縦画面推奨中",
    "本日、画面が逆さになる可能性を検知しました",
    "注意：ディスプレイ自動回転の準備が進行中です",
    "警告：画面が一時的に鏡像表示になる場合があります",
    "OS通知：ランダム回転テストが有効化されました",
    "警報：画面が90度回転するまで残り10秒",
    "システム推奨：横画面から縦画面への切替を推奨します",
    "警告：画面回転センサーが異常値を検出しました",
    "注意：本日は逆さ表示が発生する恐れがあります"
]

NOTIFY_COMMANDS = {
    'Linux': ['notify-send', '--app-name=OS警告'],
    'Darwin': ['osascript', '-e'],
    'Windows': None  # Windowsはprintで代用
}

LOG_FILE = os.path.expanduser('~/.random_os_fake_screen_rotation_alert.log')


def log_alert(message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {message}\n")


def send_notification(message):
    system = platform.system()
    if system == 'Linux':
        try:
            subprocess.run(NOTIFY_COMMANDS['Linux'] + [message], check=True)
        except Exception:
            print(f"[OS通知] {message}")
    elif system == 'Darwin':
        script = f'display notification "{message}" with title "OS警告"'
        try:
            subprocess.run(NOTIFY_COMMANDS['Darwin'] + [script], check=True)
        except Exception:
            print(f"[OS通知] {message}")
    elif system == 'Windows':
        print(f"[OS通知] {message}")
    else:
        print(f"[OS通知] {message}")


def random_alert():
    message = random.choice(ROTATION_ALERTS)
    send_notification(message)
    log_alert(message)
    return message


def list_alerts():
    for idx, msg in enumerate(ROTATION_ALERTS):
        print(f"{idx+1}. {msg}")


def show_log(num=10):
    if not os.path.exists(LOG_FILE):
        print("ログファイルが存在しません。")
        return
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for line in lines[-num:]:
        print(line.strip())


def summary():
    if not os.path.exists(LOG_FILE):
        print("ログファイルが存在しません。")
        return
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    print(f"合計通知回数: {len(lines)}")
    counts = {}
    for line in lines:
        for msg in ROTATION_ALERTS:
            if msg in line:
                counts[msg] = counts.get(msg, 0) + 1
    for msg, cnt in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"{msg}: {cnt}回")


def auto_mode(interval_min=10, interval_max=30):
    print(f"自動モード開始: {interval_min}-{interval_max}分間隔でランダム通知")
    try:
        while True:
            wait = random.randint(interval_min*60, interval_max*60)
            time.sleep(wait)
            random_alert()
    except KeyboardInterrupt:
        print("\n自動モード終了")


def parse_args():
    parser = argparse.ArgumentParser(description='OS風ジョーク画面回転警告通知')
    subparsers = parser.add_subparsers(dest='command')

    p_alert = subparsers.add_parser('alert', help='ランダムな警告を1回表示')
    p_auto = subparsers.add_parser('auto', help='一定間隔で自動的に警告を表示')
    p_auto.add_argument('--min', type=int, default=10, help='最小間隔(分)')
    p_auto.add_argument('--max', type=int, default=30, help='最大間隔(分)')
    p_list = subparsers.add_parser('list', help='全警告メッセージを表示')
    p_log = subparsers.add_parser('log', help='直近の通知ログを表示')
    p_log.add_argument('--num', type=int, default=10, help='表示件数')
    p_summary = subparsers.add_parser('summary', help='通知履歴のサマリを表示')

    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == 'alert':
        msg = random_alert()
        print(f"[通知] {msg}")
    elif args.command == 'auto':
        auto_mode(args.min, args.max)
    elif args.command == 'list':
        list_alerts()
    elif args.command == 'log':
        show_log(args.num)
    elif args.command == 'summary':
        summary()
    else:
        print("サブコマンドを指定してください (alert/auto/list/log/summary)")

if __name__ == '__main__':
    main()
