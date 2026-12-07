import sys
import os
import random
import time
import argparse
import platform
import subprocess
from datetime import datetime, timedelta

ALERT_MESSAGES = [
    "深夜モード突入。あなたのPCは今から夢を見る準備を始めます。",
    "CPUが怠ける準備を開始しました。しばらくお待ちください。",
    "指の動きが検出されません。強制スリープまで残り3分。",
    "OSが独自の省エネアルゴリズムを適用中です。詳細は非公開です。",
    "あなたの集中力が低下しています。自動的に休眠モードへ移行します。",
    "RAMが自発的に省エネモードを志願しました。",
    "キーボードが深夜静音モードを発動しました。",
    "ディスプレイが暗闇と対話を始めました。",
    "省エネ妖精がシステムを監視中です。",
    "あなたのマウスが省エネのために静止しています。",
    "OSはあなたの意図を察知し、勝手に休憩タイムを導入します。",
    "バッテリーが哲学的省エネ状態に入りました。",
    "CPUコアが『怠ける権利』を主張し始めました。",
    "あなたの目が休息を求めています。自動的に画面を半透明化します。",
    "OSが謎の省エネプロトコルを適用しました。詳細は企業秘密です。"
]

KEYWORDS = ["省エネ", "スリープ", "夜間", "CPU", "休眠", "指", "バッテリー", "RAM", "ディスプレイ", "静音", "深夜"]

NOTIFY_TITLE = "謎の省エネ警告"

HISTORY_FILE = os.path.expanduser("~/.mysterious_power_saving_alert_history.log")


def send_notification(message):
    system = platform.system()
    if system == "Darwin":
        script = f'display notification "{message}" with title "{NOTIFY_TITLE}"'
        try:
            subprocess.run(["osascript", "-e", script], check=True)
        except Exception as e:
            print(f"[WARN] 通知失敗: {e}")
            print(f"[{NOTIFY_TITLE}] {message}")
    elif system == "Linux":
        try:
            subprocess.run(["notify-send", NOTIFY_TITLE, message], check=True)
        except Exception as e:
            print(f"[WARN] 通知失敗: {e}")
            print(f"[{NOTIFY_TITLE}] {message}")
    else:
        print(f"[{NOTIFY_TITLE}] {message}")


def select_random_message():
    return random.choice(ALERT_MESSAGES)


def log_alert(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(HISTORY_FILE, "a") as f:
        f.write(f"[{timestamp}] {message}\n")


def list_history(limit=10):
    if not os.path.exists(HISTORY_FILE):
        print("履歴がありません。")
        return
    with open(HISTORY_FILE, "r") as f:
        lines = f.readlines()
        for line in lines[-limit:]:
            print(line.rstrip())


def summary_history():
    if not os.path.exists(HISTORY_FILE):
        print("履歴がありません。")
        return
    count = 0
    last_alert = None
    with open(HISTORY_FILE, "r") as f:
        for line in f:
            count += 1
            last_alert = line.rstrip()
    print(f"総警告数: {count}")
    if last_alert:
        print(f"最新: {last_alert}")


def keyword_triggered(text):
    for kw in KEYWORDS:
        if kw in text:
            return True
    return False


def idle_monitor(idle_seconds=600):
    print(f"[INFO] 入力監視を開始します ({idle_seconds}秒無操作で警告)。Ctrl+Cで終了。")
    last_input = datetime.now()
    try:
        while True:
            try:
                if os.name == 'nt':
                    # Windows未対応
                    time.sleep(5)
                    continue
                import select, sys, termios
                dr, _, _ = select.select([sys.stdin], [], [], 1)
                if dr:
                    sys.stdin.readline()
                    last_input = datetime.now()
                else:
                    if (datetime.now() - last_input).total_seconds() > idle_seconds:
                        msg = select_random_message()
                        send_notification(msg)
                        log_alert(msg)
                        last_input = datetime.now()
            except Exception:
                time.sleep(5)
    except KeyboardInterrupt:
        print("\n[INFO] 監視を終了します。")


def main():
    parser = argparse.ArgumentParser(description="謎のOS公式・不可解な省エネ警告スクリプト")
    subparsers = parser.add_subparsers(dest="command")

    alert_parser = subparsers.add_parser("alert", help="即座に謎の省エネ警告を表示")
    alert_parser.add_argument("--message", type=str, help="カスタム警告メッセージ (省略時はランダム)")

    list_parser = subparsers.add_parser("list", help="警告履歴を表示")
    list_parser.add_argument("--limit", type=int, default=10, help="表示する履歴数")

    summary_parser = subparsers.add_parser("summary", help="警告履歴のサマリーを表示")

    monitor_parser = subparsers.add_parser("monitor", help="無操作時に自動警告を出す監視モード")
    monitor_parser.add_argument("--idle", type=int, default=600, help="無操作警告までの秒数 (デフォルト600秒)")

    trigger_parser = subparsers.add_parser("trigger", help="キーワードを含むテキストで警告を発動")
    trigger_parser.add_argument("text", type=str, help="判定するテキスト")

    args = parser.parse_args()

    if args.command == "alert":
        msg = args.message if args.message else select_random_message()
        send_notification(msg)
        log_alert(msg)
    elif args.command == "list":
        list_history(args.limit)
    elif args.command == "summary":
        summary_history()
    elif args.command == "monitor":
        idle_monitor(args.idle)
    elif args.command == "trigger":
        if keyword_triggered(args.text):
            msg = select_random_message()
            send_notification(msg)
            log_alert(msg)
        else:
            print("キーワードが含まれていません。警告は発動しません。")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
