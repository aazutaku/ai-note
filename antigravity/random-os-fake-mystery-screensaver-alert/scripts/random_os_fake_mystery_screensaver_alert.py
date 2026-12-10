import sys
import random
import argparse
import platform
import subprocess
import time
try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

ALERT_MESSAGES = [
    '警告：未発見のスクリーンセーバーが自律起動中',
    'あなたのマウスが10秒間監視されています',
    'OSが謎の保存モードに移行します',
    '不明なプロセスがスクリーンセーバーを制御しています',
    '画面の一部が不可視モードに切り替わりました',
    '警告：スクリーンセーバーが自己増殖を開始',
    'セキュリティ警告：未知の入力デバイスが検出されました',
    'OS警告：システム時刻が一時的に逆行しました',
    '注意：仮想画面が重複生成されています',
    '警告：自動保存モードが解除不能状態に移行',
    '警告：スクリーンセーバーが全画面監視を開始',
    'OS情報：謎の省電力モードが有効化されました',
    '警告：不明なユーザーが一時的にログイン',
    '警告：マウスカーソルが自律移動中',
    '警告：画面の一部が非表示領域に移動しました',
    '警告：仮想デスクトップが自動生成されました',
    '警告：OSが未知の休止状態に移行します',
    '警告：スクリーンセーバーがシステム設定を変更しました',
    '警告：謎の入力イベントが検出されました',
    '警告：保存されていない作業が一時的に消失しました'
]

PREFIXES = [
    '[OS ALERT]', '[OS WARNING]', '[System Notice]', '[Security Alert]', '[System]', '[OS]', '[SysInfo]'
]

LOG_FILE = None  # ログ保存なし

def generate_random_alert():
    prefix = random.choice(PREFIXES)
    message = random.choice(ALERT_MESSAGES)
    return f"{prefix} {message}"

def show_terminal_alert(alert_message):
    print(alert_message)

def show_desktop_notification(alert_message):
    system = platform.system()
    if PLYER_AVAILABLE:
        notification.notify(
            title="OS Mystery Alert",
            message=alert_message,
            timeout=6
        )
        return True
    if system == 'Darwin':
        try:
            subprocess.run([
                'osascript', '-e',
                f'display notification "{alert_message}" with title "OS Mystery Alert"'
            ], check=True)
            return True
        except Exception:
            return False
    elif system == 'Linux':
        try:
            subprocess.run([
                'notify-send', 'OS Mystery Alert', alert_message], check=True)
            return True
        except Exception:
            return False
    elif system == 'Windows':
        try:
            import win10toast
            toaster = win10toast.ToastNotifier()
            toaster.show_toast("OS Mystery Alert", alert_message, duration=6)
            return True
        except Exception:
            return False
    return False

def run_alert(args):
    alert_message = generate_random_alert()
    notified = False
    if not args.terminal_only:
        notified = show_desktop_notification(alert_message)
    if not notified or args.terminal_only:
        show_terminal_alert(alert_message)

def run_batch(args):
    count = args.count if args.count > 0 else 5
    interval = args.interval if args.interval > 0 else 10
    for _ in range(count):
        run_alert(args)
        time.sleep(interval)

def list_messages(args):
    for idx, msg in enumerate(ALERT_MESSAGES):
        print(f"{idx+1}. {msg}")

def summary(args):
    print("-- random-os-fake-mystery-screensaver-alert Skill Summary --")
    print(f"Total unique messages: {len(ALERT_MESSAGES)}")
    print(f"Notification prefixes: {', '.join(PREFIXES)}")
    print("Desktop notification modules available:", end=' ')
    if PLYER_AVAILABLE:
        print("plyer (cross-platform)")
    else:
        print("osascript (mac), notify-send (linux), win10toast (windows)")

def parse_args():
    parser = argparse.ArgumentParser(description='Random OS Fake Mystery Screensaver Alert')
    subparsers = parser.add_subparsers(dest='command')

    parser_alert = subparsers.add_parser('alert', help='ランダム警告を1回発動')
    parser_alert.add_argument('--terminal-only', action='store_true', help='デスクトップ通知を使わずターミナルのみ表示')
    parser_alert.set_defaults(func=run_alert)

    parser_batch = subparsers.add_parser('batch', help='複数回ランダム警告を発動')
    parser_batch.add_argument('--count', type=int, default=5, help='発動回数 (デフォルト:5)')
    parser_batch.add_argument('--interval', type=int, default=10, help='間隔秒数 (デフォルト:10)')
    parser_batch.add_argument('--terminal-only', action='store_true', help='デスクトップ通知を使わずターミナルのみ表示')
    parser_batch.set_defaults(func=run_batch)

    parser_list = subparsers.add_parser('list', help='全警告メッセージ一覧')
    parser_list.set_defaults(func=list_messages)

    parser_summary = subparsers.add_parser('summary', help='Skill概要/設定表示')
    parser_summary.set_defaults(func=summary)

    return parser.parse_args()

def main():
    args = parse_args()
    if hasattr(args, 'func'):
        args.func(args)
    else:
        print("コマンドを指定してください (alert/batch/list/summary)")

if __name__ == '__main__':
    main()
