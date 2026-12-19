import random
import time
import sys
import argparse
import threading
from datetime import datetime, timedelta
try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

FAKE_MESSAGES = [
    "本日のおこづかい支給額：{yen}円",
    "システムよりボーナス駄菓子券進呈",
    "今日のご褒美：幻のポイント{pt}pt",
    "OS公式：あなたの努力に謎の称号『{title}』授与",
    "本日限定！幻のクーポンコード：{code}",
    "努力ボーナス：架空のスタンプ{stamp}枚",
    "隠し実績解除：『{achievement}』",
    "ご褒美タイム：幻のジュース券進呈",
    "OSより：やる気アップポイント{pt}pt",
    "本日のラッキーアイテム：{item}"
]
TITLES = ["がんばり屋", "無敵の集中王", "タイムトラベラー", "伝説の開発者", "隠れた功労者"]
CODES = ["YUME2024", "FAKECOIN", "DA-GA-SHI", "MOTIVATOR", "OSNINJA"]
ACHIEVEMENTS = ["連続作業記録達成", "謎のバグ討伐", "100行突破", "幻のコミット", "集中力MAX"]
ITEMS = ["消しゴム", "鉛筆", "ラムネ", "うまい棒", "幻のバッジ"]

HISTORY = []
HISTORY_LIMIT = 100


def generate_message():
    msg = random.choice(FAKE_MESSAGES)
    return msg.format(
        yen=random.randint(1, 10),
        pt=random.randint(1, 5),
        title=random.choice(TITLES),
        code=random.choice(CODES),
        stamp=random.randint(1, 3),
        achievement=random.choice(ACHIEVEMENTS),
        item=random.choice(ITEMS)
    )

def send_notification(message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    display = f"[OS通知] {message}"
    print(display)
    if PLYER_AVAILABLE:
        try:
            notification.notify(
                title="OS公式 おこづかい通知",
                message=message,
                app_name="FakePocketMoneyNotifier",
                timeout=5
            )
        except Exception as e:
            print(f"[WARN] 通知送信失敗: {e}")
    HISTORY.append({'timestamp': timestamp, 'message': message})
    if len(HISTORY) > HISTORY_LIMIT:
        HISTORY.pop(0)

def notifier_loop(interval_min=180, interval_max=600, stop_after=None):
    start_time = datetime.now()
    count = 0
    while True:
        message = generate_message()
        send_notification(message)
        count += 1
        if stop_after and count >= stop_after:
            break
        sleep_sec = random.randint(interval_min, interval_max)
        time.sleep(sleep_sec)
        if stop_after is None and (datetime.now() - start_time).total_seconds() > 8*3600:
            # 8時間以上は自動停止
            break

def list_history():
    if not HISTORY:
        print("通知履歴はありません。")
        return
    for entry in HISTORY:
        print(f"{entry['timestamp']} - {entry['message']}")

def summary():
    print(f"これまでの通知回数: {len(HISTORY)}")
    titles = set()
    for entry in HISTORY:
        if '称号' in entry['message']:
            for t in TITLES:
                if t in entry['message']:
                    titles.add(t)
    if titles:
        print(f"獲得した称号: {', '.join(titles)}")
    else:
        print("獲得称号なし")

def parse_args():
    parser = argparse.ArgumentParser(description='架空おこづかい通知スクリプト')
    subparsers = parser.add_subparsers(dest='command')

    parser_run = subparsers.add_parser('run', help='定期的に架空通知を送信')
    parser_run.add_argument('--min', type=int, default=180, help='通知間隔(秒)の最小値')
    parser_run.add_argument('--max', type=int, default=600, help='通知間隔(秒)の最大値')
    parser_run.add_argument('--count', type=int, default=None, help='通知回数の上限')

    parser_list = subparsers.add_parser('list', help='通知履歴を表示')
    parser_summary = subparsers.add_parser('summary', help='通知履歴のサマリ表示')
    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == 'run':
        print("[INFO] 架空おこづかい通知を開始します")
        notifier_loop(interval_min=args.min, interval_max=args.max, stop_after=args.count)
    elif args.command == 'list':
        list_history()
    elif args.command == 'summary':
        summary()
    else:
        print("コマンドを指定してください (run/list/summary)")

if __name__ == '__main__':
    main()
