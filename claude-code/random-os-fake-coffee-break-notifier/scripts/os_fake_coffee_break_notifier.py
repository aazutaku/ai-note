import sys
import os
import random
import time
import argparse
import platform
import subprocess
from threading import Thread

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

NOTIFICATION_MESSAGES = [
    "推奨: 今すぐ至福の珈琲抽出を開始してください。",
    "注意: コーヒーフィルター残量が低下しています。",
    "警告: カフェイン不足による生産性低下を検出しました。",
    "情報: 紅茶派も歓迎。適度な休憩を推奨します。",
    "システム: コーヒー豆在庫の確認を推奨します。",
    "OS公式: 15分ごとに深呼吸とカフェイン摂取を推奨します。",
    "警告: 連続稼働時間が閾値を超えました。コーヒーブレイクを強く推奨します。",
    "通知: カフェイン摂取ログが不足しています。",
    "推奨: マグカップの洗浄を検討してください。",
    "システム: コーヒー派・紅茶派の平和的共存を確認しました。"
]

SESSION_HISTORY = []

DEFAULT_INTERVAL = 1800  # 30分ごと
MIN_INTERVAL = 300       # 5分以上
MAX_NOTIFICATIONS = 5


def send_notification(message):
    sys_os = platform.system()
    title = "[OS通知]"
    if PLYER_AVAILABLE:
        try:
            notification.notify(title=title, message=message, timeout=8)
            return True
        except Exception:
            pass
    # Fallback: OSごとの通知
    if sys_os == "Darwin":
        try:
            subprocess.run(["osascript", "-e", f'display notification "{message}" with title "{title}"'], check=True)
            return True
        except Exception:
            pass
    elif sys_os == "Linux":
        if shutil_which("notify-send"):
            try:
                subprocess.run(["notify-send", title, message], check=True)
                return True
            except Exception:
                pass
    elif sys_os == "Windows":
        try:
            import win10toast
            toaster = win10toast.ToastNotifier()
            toaster.show_toast(title, message, duration=8)
            return True
        except Exception:
            pass
    # ターミナル出力
    print(f"{title} {message}")
    return False

def shutil_which(cmd):
    """shutil.which の簡易実装 (Python3.3未満対策)"""
    for path in os.environ.get("PATH", "").split(os.pathsep):
        exe = os.path.join(path.strip('"'), cmd)
        if os.path.isfile(exe) and os.access(exe, os.X_OK):
            return exe
    return None

def random_message():
    msg = random.choice(NOTIFICATION_MESSAGES)
    while SESSION_HISTORY and msg == SESSION_HISTORY[-1]:
        msg = random.choice(NOTIFICATION_MESSAGES)
    SESSION_HISTORY.append(msg)
    if len(SESSION_HISTORY) > MAX_NOTIFICATIONS:
        SESSION_HISTORY.pop(0)
    return msg

def notify_loop(interval, count):
    shown = 0
    while shown < count:
        msg = random_message()
        send_notification(msg)
        shown += 1
        if shown < count:
            time.sleep(interval)

def log_session():
    log_file = os.path.expanduser("~/.fake_coffee_break_log.txt")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')}\t{SESSION_HISTORY[-1]}\n")

def list_log():
    log_file = os.path.expanduser("~/.fake_coffee_break_log.txt")
    if not os.path.exists(log_file):
        print("ログファイルが存在しません。")
        return
    with open(log_file, encoding="utf-8") as f:
        for line in f:
            print(line.rstrip())

def summary_log():
    log_file = os.path.expanduser("~/.fake_coffee_break_log.txt")
    if not os.path.exists(log_file):
        print("ログファイルが存在しません。")
        return
    counts = {}
    with open(log_file, encoding="utf-8") as f:
        for line in f:
            msg = line.strip().split("\t", 1)[-1]
            counts[msg] = counts.get(msg, 0) + 1
    for msg, cnt in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"{msg}: {cnt}回")

def main():
    parser = argparse.ArgumentParser(description="謎のOS公式・コーヒーブレイク推奨通知スキル")
    subparsers = parser.add_subparsers(dest="command")

    run_parser = subparsers.add_parser("run", help="通知をランダムに発生させる")
    run_parser.add_argument("-n", "--number", type=int, default=3, help="通知回数 (デフォルト: 3)")
    run_parser.add_argument("-i", "--interval", type=int, default=DEFAULT_INTERVAL, help="通知間隔秒 (デフォルト: 1800)")
    run_parser.add_argument("--instant", action="store_true", help="間隔を無視して即時連続通知")

    log_parser = subparsers.add_parser("log", help="通知ログを表示")
    list_parser = subparsers.add_parser("list", help="通知ログを一覧表示")
    summary_parser = subparsers.add_parser("summary", help="通知内容ごとの発生回数を集計")

    args = parser.parse_args()
    if args.command == "run":
        interval = max(MIN_INTERVAL, args.interval)
        count = max(1, min(MAX_NOTIFICATIONS, args.number))
        if args.instant:
            for _ in range(count):
                msg = random_message()
                send_notification(msg)
                log_session()
        else:
            def loop_and_log():
                for _ in range(count):
                    msg = random_message()
                    send_notification(msg)
                    log_session()
                    if _ < count - 1:
                        time.sleep(interval)
            t = Thread(target=loop_and_log)
            t.start()
            t.join()
    elif args.command == "log":
        list_log()
    elif args.command == "list":
        list_log()
    elif args.command == "summary":
        summary_log()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
