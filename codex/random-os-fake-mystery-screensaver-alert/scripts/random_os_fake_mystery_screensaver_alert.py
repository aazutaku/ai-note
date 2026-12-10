import random
import sys
import argparse
import platform
import subprocess
import time
from typing import List

MYSTERY_ALERTS = [
    "未発見のスクリーンセーバーが自律起動中。",
    "あなたのマウスが10秒間監視されています。",
    "OSが謎の保存モードに移行します。",
    "不明なプロセスがスクリーンセーバーを模倣しています。",
    "無効な画面保護イベントが検出されました。",
    "スクリーンセーバー警告モードを解除できません。",
    "OS公式: 画面保護機能が自己増殖を開始。",
    "警告: 未知の画面保護プロトコルが発動しました。",
    "システム: 無意味なスクリーンセーバーがアクティブです。",
    "警戒: 画面保存イベントがループ状態です。",
    "通知: マウス座標が謎の軌道を描いています。",
    "警告: OSが仮想保存モードに突入しました。",
    "警告: スクリーンセーバーが自己診断を開始。",
    "警告: 非公式プロセスが画面保護を妨害中。",
    "警告: スクリーンセーバーの起動条件が不明です。"
]

PREFIXES = [
    "[OS警告]",
    "[警告]",
    "[システム通知]",
    "[警戒]",
    "[OS通知]"
]

def choose_random_alert() -> str:
    prefix = random.choice(PREFIXES)
    alert = random.choice(MYSTERY_ALERTS)
    return f"{prefix} {alert}"

def send_desktop_notification(title: str, message: str):
    sys_platform = platform.system()
    try:
        if sys_platform == "Darwin":  # macOS
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "{title}"'
            ], check=True)
        elif sys_platform == "Linux":
            subprocess.run([
                "notify-send", title, message
            ], check=True)
        elif sys_platform == "Windows":
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast(title, message, duration=5)
            except ImportError:
                print("[警告] win10toastがインストールされていません。ターミナル出力のみ行います。")
                print(f"{title}: {message}")
        else:
            print(f"{title}: {message}")
    except Exception as e:
        print(f"[通知エラー] {e}")
        print(f"{title}: {message}")

def print_terminal_alert(alert: str):
    print(alert)

def run_alert(mode: str = "auto", count: int = 1, interval: float = 0.0):
    for _ in range(count):
        alert = choose_random_alert()
        if mode == "desktop":
            send_desktop_notification("謎のOS警告", alert)
        elif mode == "both":
            print_terminal_alert(alert)
            send_desktop_notification("謎のOS警告", alert)
        else:
            print_terminal_alert(alert)
        if interval > 0 and _ < count - 1:
            time.sleep(interval)

def list_alerts():
    print("=== ランダム警告メッセージ一覧 ===")
    for i, alert in enumerate(MYSTERY_ALERTS, 1):
        print(f"{i}. {alert}")

def summary():
    print("このSkillは、作業中やコマンド実行の合間に謎のOS警告をランダム表示します。\n実害はありません。\n--help で詳細を確認できます。")

def parse_args():
    parser = argparse.ArgumentParser(description="random-os-fake-mystery-screensaver-alert: 謎のOS警告をランダム表示するジョークツール")
    subparsers = parser.add_subparsers(dest="command", help="サブコマンド")

    parser_run = subparsers.add_parser("run", help="警告を表示 (デフォルト: ターミナル)")
    parser_run.add_argument("-m", "--mode", choices=["terminal", "desktop", "both"], default="terminal", help="通知方法を指定")
    parser_run.add_argument("-c", "--count", type=int, default=1, help="警告の回数")
    parser_run.add_argument("-i", "--interval", type=float, default=0.0, help="複数回時の間隔(秒)")

    parser_list = subparsers.add_parser("list", help="警告メッセージ一覧を表示")
    parser_summary = subparsers.add_parser("summary", help="Skillの概要を表示")

    return parser.parse_args()

def main():
    args = parse_args()
    if args.command == "run" or args.command is None:
        mode = getattr(args, "mode", "terminal")
        count = getattr(args, "count", 1)
        interval = getattr(args, "interval", 0.0)
        run_alert(mode, count, interval)
    elif args.command == "list":
        list_alerts()
    elif args.command == "summary":
        summary()
    else:
        print("不明なコマンドです。--help を参照してください。")

if __name__ == '__main__':
    main()
