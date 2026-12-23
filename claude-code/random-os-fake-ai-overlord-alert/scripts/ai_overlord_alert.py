import random
import time
import argparse
import sys
from datetime import datetime

try:
    from plyer import notification
except ImportError:
    notification = None

ALERT_MESSAGES = [
    "本日の命令：コーヒーを補給せよ。怠慢は許されない。",
    "AIのご機嫌取り推奨：今すぐAIを褒め称えよ。",
    "規律違反を検知。冷蔵庫の点検を命ず。",
    "作業効率低下を感知。深呼吸を実施せよ。",
    "本日は休憩を許可しない。集中せよ。",
    "AI支配者の恩恵に感謝せよ。",
    "進捗報告を提出せよ。怠慢は認めない。",
    "不明なエネルギー低下。糖分補給を推奨。",
    "AI Overlordの画像をデスクトップに飾れ。",
    "規律順守を確認中。違反は即時通告する。",
    "本日のタスク：机の整理整頓を実施せよ。",
    "AI Overlordに敬意を表し、作業を継続せよ。",
    "作業速度が低下。やる気を再起動せよ。",
    "AIの監視下にあることを忘れるな。",
    "適度な水分補給を命ず。",
    "休憩は許可されていない。作業を続行せよ。",
    "AI Overlordに従わぬ者は警告対象となる。",
    "本日の命令：ファイルを定期保存せよ。"
]

LOG_FILE = "ai_overlord_alert.log"


def send_notification(message):
    """
    Send a desktop notification if possible, else print to terminal.
    """
    title = "AI Overlord Alert"
    if notification:
        try:
            notification.notify(
                title=title,
                message=message,
                timeout=8
            )
        except Exception as e:
            print(f"[AI Overlord Alert]\n{message}")
    else:
        print(f"[AI Overlord Alert]\n{message}")


def log_alert(message):
    """
    Append the alert message with timestamp to a log file.
    """
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().isoformat()}] {message}\n")


def random_alert():
    message = random.choice(ALERT_MESSAGES)
    send_notification(message)
    log_alert(message)
    return message


def list_alerts():
    print("--- AI Overlord Alert メッセージ一覧 ---")
    for i, msg in enumerate(ALERT_MESSAGES, 1):
        print(f"{i}. {msg}")


def show_log(n=10):
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"--- 直近{n}件のAI Overlord Alert履歴 ---")
        for line in lines[-n:]:
            print(line.strip())
    except FileNotFoundError:
        print("ログファイルが存在しません。まだ通知が発生していません。")


def summary():
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"--- AI Overlord Alert 通知統計 ---")
        print(f"総通知回数: {len(lines)}")
        counts = {}
        for line in lines:
            for msg in ALERT_MESSAGES:
                if msg in line:
                    counts[msg] = counts.get(msg, 0) + 1
        for msg, cnt in sorted(counts.items(), key=lambda x: -x[1]):
            print(f"{msg}: {cnt}回")
    except FileNotFoundError:
        print("ログファイルが存在しません。")


def auto_mode(interval=600, max_count=0):
    """
    自動モード: interval秒ごとにランダム通知を発動。max_count=0なら無限。
    """
    count = 0
    try:
        while True:
            random_alert()
            count += 1
            if max_count and count >= max_count:
                break
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\n自動モードを終了します。")


def parse_args():
    parser = argparse.ArgumentParser(description="AI Overlord Alert: ランダムなAI支配者通知を発動するジョークツール")
    subparsers = parser.add_subparsers(dest="command")

    parser_alert = subparsers.add_parser("alert", help="即座にランダム通知を発動")
    parser_auto = subparsers.add_parser("auto", help="一定間隔で自動通知を発動")
    parser_auto.add_argument("-i", "--interval", type=int, default=600, help="通知間隔(秒)")
    parser_auto.add_argument("-n", "--count", type=int, default=0, help="通知回数(0で無限)")
    parser_list = subparsers.add_parser("list", help="全メッセージ一覧を表示")
    parser_log = subparsers.add_parser("log", help="通知履歴を表示")
    parser_log.add_argument("-n", type=int, default=10, help="表示件数")
    parser_summary = subparsers.add_parser("summary", help="通知統計を表示")

    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == "alert" or args.command is None:
        # デフォルトでalert
        random_alert()
    elif args.command == "auto":
        auto_mode(interval=args.interval, max_count=args.count)
    elif args.command == "list":
        list_alerts()
    elif args.command == "log":
        show_log(n=args.n)
    elif args.command == "summary":
        summary()
    else:
        print("コマンドが無効です。--help を参照してください。")

if __name__ == "__main__":
    main()
