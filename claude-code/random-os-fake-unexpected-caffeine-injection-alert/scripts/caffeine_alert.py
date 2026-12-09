import sys
import time
import random
import argparse
import platform
import subprocess
from datetime import datetime, timedelta

CAFFEINE_MESSAGES = [
    "[警告] OS公式通知: 予期せぬカフェインが端末に注入されました。\n副作用: テンション暴走・作業効率爆上げの可能性あり。",
    "[ALERT] Caffeine injection detected! System motivation level: OVERDRIVE.",
    "[INFO] 本日2回目のカフェイン注入が確認されました。深呼吸を推奨します。",
    "[WARNING] Unscheduled caffeine boost applied. Proceed with hyper-productivity.",
    "[NOTICE] カフェイン注入イベント: システム・テンションが異常値です。",
    "[SYSTEM] Unexpected caffeine detected. Possible side effects: unstoppable energy.",
    "[警告] カフェイン過多: 作業効率が一時的に限界突破します。",
    "[INFO] Caffeine injection: Motivation turbo mode enabled.",
    "[ALERT] 端末にカフェインが強制注入されました。冷静さを保ってください。",
    "[SYSTEM] Caffeine event: Productivity spike imminent."
]

LOG_FILE = 'caffeine_alert.log'


def log_event(message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {message}\n")


def show_notification(message):
    system = platform.system()
    try:
        if system == 'Linux':
            subprocess.run(['notify-send', '--icon=dialog-warning', 'Caffeine Alert', message], check=False)
        elif system == 'Darwin':
            script = f'display notification "{message}" with title "Caffeine Alert"'
            subprocess.run(['osascript', '-e', script], check=False)
        elif system == 'Windows':
            # Use toast notification via powershell
            toast = f'[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null;'
            toast += f'$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02);'
            toast += f'$template.GetElementsByTagName("text")[0].AppendChild($template.CreateTextNode("Caffeine Alert")) > $null;'
            toast += f'$template.GetElementsByTagName("text")[1].AppendChild($template.CreateTextNode("{message}")) > $null;'
            toast += f'$toast = [Windows.UI.Notifications.ToastNotification]::new($template);'
            toast += f'[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("CaffeineSkill").Show($toast)'
            subprocess.run(['powershell', '-Command', toast], check=False)
        else:
            print(message)
    except Exception as e:
        print(message)
        log_event(f"[ERROR] Notification failed: {e}")


def random_caffeine_alert():
    message = random.choice(CAFFEINE_MESSAGES)
    show_notification(message)
    log_event(message)
    print(message)


def run_random_loop(min_interval=300, max_interval=1800, max_events=None):
    count = 0
    print(f"[CaffeineAlert] ランダム通知モード開始 ({min_interval}-{max_interval}秒間隔)")
    try:
        while True:
            wait = random.randint(min_interval, max_interval)
            time.sleep(wait)
            random_caffeine_alert()
            count += 1
            if max_events and count >= max_events:
                break
    except KeyboardInterrupt:
        print("[CaffeineAlert] 停止されました。")


def list_logs(limit=10):
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()[-limit:]
            print(''.join(lines))
    except FileNotFoundError:
        print("[CaffeineAlert] ログがありません。")


def summary():
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        print(f"[CaffeineAlert] 通知履歴: {len(lines)}件")
        if lines:
            print(f"最初: {lines[0].strip()}")
            print(f"最新: {lines[-1].strip()}")
    except FileNotFoundError:
        print("[CaffeineAlert] ログがありません。")


def main():
    parser = argparse.ArgumentParser(description='Random OS Fake Unexpected Caffeine Injection Alert')
    subparsers = parser.add_subparsers(dest='command')

    parser_alert = subparsers.add_parser('alert', help='即時カフェイン注入通知')
    parser_random = subparsers.add_parser('random', help='ランダム間隔で通知 (デフォルト: 5-30分)')
    parser_random.add_argument('--min', type=int, default=300, help='最小間隔(秒)')
    parser_random.add_argument('--max', type=int, default=1800, help='最大間隔(秒)')
    parser_random.add_argument('--max-events', type=int, default=None, help='最大通知回数')
    parser_list = subparsers.add_parser('list', help='通知ログを表示')
    parser_list.add_argument('--limit', type=int, default=10, help='表示件数')
    parser_summary = subparsers.add_parser('summary', help='通知履歴のサマリ表示')

    args = parser.parse_args()

    if args.command == 'alert' or args.command is None:
        random_caffeine_alert()
    elif args.command == 'random':
        run_random_loop(min_interval=args.min, max_interval=args.max, max_events=args.max_events)
    elif args.command == 'list':
        list_logs(limit=args.limit)
    elif args.command == 'summary':
        summary()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
