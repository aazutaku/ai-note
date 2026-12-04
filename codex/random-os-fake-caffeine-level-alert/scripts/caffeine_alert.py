import argparse
import random
import sys
import time
import platform
import subprocess

try:
    import notify2
except ImportError:
    notify2 = None
try:
    from plyer import notification
except ImportError:
    notification = None

CAFFEINE_LEVELS = [
    'コーヒー1杯分',
    'エスプレッソ0.5杯分',
    'カフェイン検出不能',
    'エナジードリンク0.3本相当',
    '紅茶2杯分',
    'エスプレッソ0.2杯分',
    'コーヒー0.1杯分',
    'カフェイン枯渇',
    '抹茶1杯分',
    '集中力ゼロ',
]

EFFICIENCY_LEVELS = [
    '作業効率 63%',
    '眠気指数 87%',
    '集中力残量はコーヒー1杯分',
    '次の休憩まで 12分',
    '推定: 眠気指数 92%',
    '推定: 集中力残量はエスプレッソ0.2杯分',
    '推定: 作業効率 41%',
    '推定: 眠気指数 70%',
    '推定: 次の休憩まで 5分',
    '推定: 集中力低下中',
]

NOTIFICATION_HEADERS = [
    '血中カフェイン濃度が枯渇寸前です！',
    '警告: カフェイン検出不能。休憩を推奨します。',
    '残留カフェイン: {}',
    '集中力低下を検知。カフェイン補給を検討してください。',
    '警告: 血中カフェイン濃度が危険域です',
    'OS通知: 眠気増大中',
    'OS通知: カフェイン残量不足',
    'OS通知: 集中力アラート',
]


def random_message():
    header = random.choice(NOTIFICATION_HEADERS)
    if '{}' in header:
        level = random.choice(CAFFEINE_LEVELS)
        header = header.format(level)
    else:
        level = random.choice(CAFFEINE_LEVELS)
    efficiency = random.choice(EFFICIENCY_LEVELS)
    return header, efficiency


def notify_desktop(title, message):
    system = platform.system()
    if system == 'Linux' and notify2:
        try:
            notify2.init('Caffeine Alert')
            n = notify2.Notification(title, message)
            n.show()
            return True
        except Exception as e:
            return False
    elif system == 'Darwin':
        try:
            subprocess.run([
                'osascript', '-e',
                f'display notification "{message}" with title "{title}"'
            ], check=True)
            return True
        except Exception:
            return False
    elif system == 'Windows' and notification:
        try:
            notification.notify(title=title, message=message, timeout=5)
            return True
        except Exception:
            return False
    return False


def print_terminal(title, message):
    print(f"[OS通知] {title}")
    print(message)
    print('---')


def alert_once(args):
    header, efficiency = random_message()
    notified = False
    if not args.terminal:
        notified = notify_desktop(header, efficiency)
    if not notified or args.terminal:
        print_terminal(header, efficiency)


def alert_loop(args):
    try:
        while True:
            interval = random.randint(args.min_interval, args.max_interval)
            alert_once(args)
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\n[終了] カフェインアラートを停止しました。")


def list_examples(args):
    for _ in range(args.count):
        header, efficiency = random_message()
        print_terminal(header, efficiency)


def parse_args():
    parser = argparse.ArgumentParser(
        description='謎のOS公式カフェイン残量通知をデスクトップ/ターミナルにランダム表示')
    subparsers = parser.add_subparsers(dest='command')

    parser_alert = subparsers.add_parser('alert', help='1回だけ通知を表示')
    parser_alert.add_argument('--terminal', action='store_true', help='デスクトップ通知せずターミナル出力のみ')
    parser_alert.set_defaults(func=alert_once)

    parser_loop = subparsers.add_parser('loop', help='一定間隔でランダム通知')
    parser_loop.add_argument('--min-interval', type=int, default=60, help='通知間隔(秒)の最小値')
    parser_loop.add_argument('--max-interval', type=int, default=300, help='通知間隔(秒)の最大値')
    parser_loop.add_argument('--terminal', action='store_true', help='デスクトップ通知せずターミナル出力のみ')
    parser_loop.set_defaults(func=alert_loop)

    parser_list = subparsers.add_parser('list', help='サンプル通知を複数表示')
    parser_list.add_argument('--count', type=int, default=5, help='表示する通知例の数')
    parser_list.set_defaults(func=list_examples)

    return parser.parse_args()


def main():
    args = parse_args()
    if not args.command:
        print('使い方: python caffeine_alert.py [alert|loop|list] [オプション]')
        return
    args.func(args)

if __name__ == '__main__':
    main()
