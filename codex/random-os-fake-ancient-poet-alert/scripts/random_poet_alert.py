import sys
import os
import random
import time
import argparse
import platform
import subprocess
from datetime import datetime

POET_ALERTS = [
    {'author': '杜甫', 'text': '人生七十古来稀なり、バグは常に新し。'},
    {'author': 'OS管理者', 'text': '無用の用、これを知る者は少なし。'},
    {'author': '李白', 'text': '春眠暁を覚えず。コードもまた然り。'},
    {'author': '謎の詩人', 'text': 'echoは叫ぶ、しかし誰も聞かぬ。'},
    {'author': 'OS詩的警告', 'text': 'ファイルを保存せよ、されど保存に執着するな。'},
    {'author': '古代詩人', 'text': '道は遠くとも一歩より始まる。'},
    {'author': 'OS公式', 'text': 'プロセスは生まれ、やがてゾンビとなる。'},
    {'author': '杜甫', 'text': '国破れて山河あり、ログ消えてデータなし。'},
    {'author': '李白', 'text': '君不見高堂明鏡悲白髪、コマンド一発で全て消ゆ。'},
    {'author': '謎のOS管理者', 'text': 'sudoの前に自分を疑え。'},
    {'author': '古代詩人', 'text': 'lsは人生、cdは選択。'},
    {'author': 'OS公式', 'text': 'セグメンテーション違反、それは詩的断絶。'}
]

HISTORY_FILE = os.path.expanduser('~/.poet_alert_history.log')


def pick_random_alert():
    alert = random.choice(POET_ALERTS)
    return alert


def format_alert(alert):
    return f"[{alert['author']}より一言]\n{alert['text']}"


def send_terminal_alert(alert):
    msg = format_alert(alert)
    border = '=' * 40
    print(f"\n{border}\n{msg}\n{border}\n")


def send_os_notification(alert):
    msg_title = f"{alert['author']}警句通知"
    msg_body = alert['text']
    system = platform.system()
    try:
        if system == 'Linux':
            subprocess.run(['notify-send', msg_title, msg_body], check=False)
        elif system == 'Darwin':
            osa_script = f'display notification "{msg_body}" with title "{msg_title}"'
            subprocess.run(['osascript', '-e', osa_script], check=False)
        elif system == 'Windows':
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast(msg_title, msg_body, duration=5)
            except ImportError:
                pass  # Windows通知はwin10toastが必要
    except Exception as e:
        pass  # 通知失敗は無視


def log_alert(alert):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(HISTORY_FILE, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {alert['author']}: {alert['text']}\n")


def list_history(limit=10):
    if not os.path.exists(HISTORY_FILE):
        print("履歴はありません。")
        return
    with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        for line in lines[-limit:]:
            print(line.strip())


def summary_history():
    if not os.path.exists(HISTORY_FILE):
        print("履歴はありません。")
        return
    counts = {}
    with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            for alert in POET_ALERTS:
                if alert['author'] in line:
                    counts[alert['author']] = counts.get(alert['author'], 0) + 1
    print("警句通知の発生回数:")
    for author, cnt in counts.items():
        print(f"{author}: {cnt}")


def main():
    parser = argparse.ArgumentParser(description='random-os-fake-ancient-poet-alert')
    subparsers = parser.add_subparsers(dest='command', help='サブコマンド')

    parser_alert = subparsers.add_parser('alert', help='詩人警句を即時発火')
    parser_alert.add_argument('--os-notify', action='store_true', help='OS通知も同時に行う')

    parser_list = subparsers.add_parser('list', help='通知履歴を表示')
    parser_list.add_argument('--limit', type=int, default=10, help='表示件数')

    parser_summary = subparsers.add_parser('summary', help='通知履歴の集計')

    parser_daemon = subparsers.add_parser('daemon', help='作業中に自動で警句通知を発火')
    parser_daemon.add_argument('--interval', type=int, default=900, help='通知間隔(秒)')
    parser_daemon.add_argument('--os-notify', action='store_true', help='OS通知も同時に行う')

    args = parser.parse_args()

    if args.command == 'alert':
        alert = pick_random_alert()
        send_terminal_alert(alert)
        if args.os_notify:
            send_os_notification(alert)
        log_alert(alert)
    elif args.command == 'list':
        list_history(limit=args.limit)
    elif args.command == 'summary':
        summary_history()
    elif args.command == 'daemon':
        try:
            while True:
                alert = pick_random_alert()
                send_terminal_alert(alert)
                if args.os_notify:
                    send_os_notification(alert)
                log_alert(alert)
                time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\n自動警句通知を終了します。")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
