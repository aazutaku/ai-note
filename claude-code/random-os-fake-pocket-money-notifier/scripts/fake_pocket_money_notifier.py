import random
import time
import argparse
import sys
from datetime import datetime, timedelta

try:
    from plyer import notification
except ImportError:
    notification = None

FAKE_REWARDS = [
    "本日のおこづかい支給額：{amount}円",
    "システムよりボーナス駄菓子券を進呈しました",
    "今日の気まぐれ報酬：謎ポイント{points}pt",
    "OS公式：特別サブレ{count}枚分を付与",
    "本日の幻の残高：{amount}円増加しました",
    "管理者より：夢のボーナス{amount}円",
    "システム抽選：レア駄菓子券{count}枚",
    "運営より：今日だけの幻ポイント{points}pt",
    "特別支給：バーチャルクーポン{amount}円分",
    "本日のご褒美：謎のコイン{count}枚"
]

MIN_INTERVAL = 600  # seconds (10分)
MAX_INTERVAL = 3600 # seconds (1時間)

HISTORY_LIMIT = 50

class Notifier:
    def __init__(self):
        self.history = []

    def random_message(self):
        template = random.choice(FAKE_REWARDS)
        amount = random.randint(1, 12)
        points = random.randint(5, 99)
        count = random.randint(1, 3)
        msg = template.format(amount=amount, points=points, count=count)
        return msg

    def notify(self, message):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        full_message = f"[OS通知] {message}"
        print(full_message)
        if notification:
            try:
                notification.notify(
                    title="OS公式 おこづかい通知",
                    message=message,
                    timeout=6
                )
            except Exception as e:
                print(f"[WARN] 通知APIエラー: {e}")
        self.history.append((timestamp, message))
        if len(self.history) > HISTORY_LIMIT:
            self.history = self.history[-HISTORY_LIMIT:]

    def run_random(self, min_interval=MIN_INTERVAL, max_interval=MAX_INTERVAL):
        print("[INFO] ランダムおこづかい通知モード開始。Ctrl+Cで終了。")
        try:
            while True:
                wait = random.randint(min_interval, max_interval)
                time.sleep(wait)
                msg = self.random_message()
                self.notify(msg)
        except KeyboardInterrupt:
            print("\n[INFO] 通知ループ終了。")

    def send_once(self):
        msg = self.random_message()
        self.notify(msg)

    def show_history(self):
        if not self.history:
            print("[INFO] 通知履歴はありません。")
            return
        print("[通知履歴 最新{0}件]".format(len(self.history)))
        for ts, msg in self.history:
            print(f"{ts} {msg}")

    def summary(self):
        print("[INFO] 通知回数: {0}".format(len(self.history)))
        last = self.history[-1][0] if self.history else "-"
        print(f"[INFO] 最終通知: {last}")


def parse_args():
    parser = argparse.ArgumentParser(description="謎のOS公式おこづかい通知スクリプト")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_once = subparsers.add_parser("once", help="1回だけ通知を送る")

    p_loop = subparsers.add_parser("loop", help="ランダム間隔で通知ループ")
    p_loop.add_argument("--min", type=int, default=MIN_INTERVAL, help="最小間隔(秒)")
    p_loop.add_argument("--max", type=int, default=MAX_INTERVAL, help="最大間隔(秒)")

    p_hist = subparsers.add_parser("history", help="通知履歴を表示")
    p_sum = subparsers.add_parser("summary", help="通知履歴のサマリー")

    return parser.parse_args()


def main():
    args = parse_args()
    notifier = Notifier()

    if args.command == "once":
        notifier.send_once()
    elif args.command == "loop":
        minv = args.min
        maxv = args.max
        if minv < 1 or maxv < minv:
            print("[ERROR] 無効な間隔指定")
            sys.exit(1)
        notifier.run_random(minv, maxv)
    elif args.command == "history":
        notifier.show_history()
    elif args.command == "summary":
        notifier.summary()
    else:
        print("[ERROR] 未知のコマンド")
        sys.exit(1)

if __name__ == '__main__':
    main()
