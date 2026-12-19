import random
import time
import argparse
import sys
import os
from datetime import datetime, timedelta

try:
    import notify2
    NOTIFY_AVAILABLE = True
except ImportError:
    NOTIFY_AVAILABLE = False

NOTIFICATION_TEMPLATES = [
    '本日のおこづかい支給額：{amount}円',
    'システムよりボーナス駄菓子券進呈',
    '連続稼働ボーナス：幻の{points}ポイント加算',
    'OS公式：やる気応援称号「{title}」授与',
    '本日のラッキーアイテム：{item}',
    '謎のOS公式：{amount}円分の幻クーポン発行',
    'おつかれさま！本日のご褒美：{item}',
    'シークレット報酬：{points}ポイント（実体なし）',
    'OS管理者より：やる気アップボーナス{amount}円',
    '本日の称号：「{title}」を獲得しました',
]

TITLES = ['がんばり屋', 'やる気王', '連続稼働マスター', '幻の勇者', 'OSの申し子', 'やる気エンジン全開', '駄菓子マイスター']
ITEMS = ['消しゴム1個', 'うまい棒', '謎のバッジ', 'ガチャコイン', '幻のきびだんご', '小さなメダル', '駄菓子券']

LOG_FILE = os.path.expanduser('~/.fake_pocket_money_log')


def random_notification():
    template = random.choice(NOTIFICATION_TEMPLATES)
    amount = random.randint(1, 10)
    points = random.randint(1, 20)
    title = random.choice(TITLES)
    item = random.choice(ITEMS)
    msg = template.format(amount=amount, points=points, title=title, item=item)
    return msg


def send_notification(msg):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_entry = f'[{timestamp}] {msg}\n'
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(log_entry)
    # Try desktop notification if available
    if NOTIFY_AVAILABLE:
        notify2.init('FakePocketMoney')
        n = notify2.Notification('OS通知', msg)
        n.set_timeout(5000)
        n.show()
    else:
        print(f'[OS通知] {msg}')


def list_logs(limit=10):
    if not os.path.exists(LOG_FILE):
        print('まだ通知履歴がありません。')
        return
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for line in lines[-limit:]:
        print(line.strip())


def summary():
    if not os.path.exists(LOG_FILE):
        print('まだ通知履歴がありません。')
        return
    count = 0
    bonus_total = 0
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            count += 1
            if '円' in line:
                try:
                    yen = int(''.join([c for c in line if c.isdigit()]))
                    bonus_total += yen
                except Exception:
                    continue
    print(f'累計通知回数: {count}')
    print(f'架空おこづかい合計: {bonus_total}円（実際には付与されません）')


def run_random_loop(interval_min=40, interval_max=70, once=False):
    try:
        while True:
            msg = random_notification()
            send_notification(msg)
            if once:
                break
            sleep_time = random.randint(interval_min * 60, interval_max * 60)
            time.sleep(sleep_time)
    except KeyboardInterrupt:
        print('通知ループを終了します。')


def parse_args():
    parser = argparse.ArgumentParser(description='random-os-fake-pocket-money-notifier')
    subparsers = parser.add_subparsers(dest='command')

    parser_log = subparsers.add_parser('log', help='最新の通知履歴を表示')
    parser_log.add_argument('--limit', type=int, default=10, help='表示件数')

    parser_summary = subparsers.add_parser('summary', help='累計通知・架空おこづかい合計を表示')

    parser_run = subparsers.add_parser('run', help='ランダム通知を開始')
    parser_run.add_argument('--once', action='store_true', help='1回だけ通知して終了')
    parser_run.add_argument('--interval-min', type=int, default=40, help='通知間隔（分）最小')
    parser_run.add_argument('--interval-max', type=int, default=70, help='通知間隔（分）最大')

    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == 'log':
        list_logs(limit=args.limit)
    elif args.command == 'summary':
        summary()
    elif args.command == 'run':
        run_random_loop(interval_min=args.interval_min, interval_max=args.interval_max, once=args.once)
    else:
        print('コマンド例:')
        print('  python fake_pocket_money_notifier.py run --once')
        print('  python fake_pocket_money_notifier.py log')
        print('  python fake_pocket_money_notifier.py summary')

if __name__ == '__main__':
    main()
