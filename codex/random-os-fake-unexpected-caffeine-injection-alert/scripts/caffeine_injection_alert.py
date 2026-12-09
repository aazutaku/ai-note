import argparse
import random
import sys
import time
import threading
import platform
import subprocess

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

CAFFEINE_MESSAGES = [
    {
        'title': 'OS Alert',
        'body': '予期せぬカフェイン注入が完了しました。\n副作用: テンションが一時的に上昇する可能性があります。'
    },
    {
        'title': 'System Notification',
        'body': '本日 {time}、端末にカフェインが強制注入されました。\nご注意: 集中力が異常に高まる場合があります。'
    },
    {
        'title': '警告',
        'body': 'カフェインインジェクション: 成功。\n副作用: 謎のやる気ブーストを検出。'
    },
    {
        'title': 'Security Notice',
        'body': 'OSによるカフェイン注入が検知されました。\n副作用: 作業効率の急上昇。'
    },
    {
        'title': 'System Message',
        'body': 'カフェインレベルが上昇しました。\n副作用: 謎のハイテンション。'
    },
    {
        'title': 'Attention',
        'body': '本端末にカフェインが自動注入されました。\n副作用: やる気が止まらない可能性。'
    },
    {
        'title': 'Warning',
        'body': 'カフェイン注入イベント発生。\n副作用: 集中力暴走の危険あり。'
    },
    {
        'title': 'Notice',
        'body': 'カフェインインジェクション完了。\n副作用: 作業スピードが一時的に上昇。'
    },
]

TERMINAL_TEMPLATES = [
    '[{title}] {body}',
    '== {title} ==\n{body}',
    '*** {title} ***\n{body}'
]

def random_message():
    msg = random.choice(CAFFEINE_MESSAGES)
    now = time.strftime('%H:%M')
    body = msg['body'].replace('{time}', now)
    return msg['title'], body

def send_desktop_notification(title, message):
    if not PLYER_AVAILABLE:
        return False
    try:
        notification.notify(
            title=title,
            message=message,
            app_name='OS Caffeine Injector',
            timeout=8
        )
        return True
    except Exception:
        return False

def send_terminal_message(title, message):
    template = random.choice(TERMINAL_TEMPLATES)
    print(template.format(title=title, body=message))

def alert_once():
    title, body = random_message()
    desktop_shown = send_desktop_notification(title, body)
    send_terminal_message(title, body)
    return desktop_shown

def alert_loop(min_interval=600, max_interval=2400, count=None):
    shown = 0
    i = 0
    while True:
        if count is not None and i >= count:
            break
        interval = random.randint(min_interval, max_interval)
        time.sleep(interval)
        alert_once()
        shown += 1
        i += 1
    return shown

def parse_args():
    parser = argparse.ArgumentParser(
        description='Random OS Fake Unexpected Caffeine Injection Alert Skill'
    )
    subparsers = parser.add_subparsers(dest='command', required=False)

    parser_once = subparsers.add_parser('once', help='1回だけカフェイン注入通知を表示')
    parser_loop = subparsers.add_parser('loop', help='ランダム間隔で繰り返し通知')
    parser_loop.add_argument('--min', type=int, default=600, help='最小間隔(秒)')
    parser_loop.add_argument('--max', type=int, default=2400, help='最大間隔(秒)')
    parser_loop.add_argument('--count', type=int, default=None, help='通知回数(省略時は無限)')
    parser_test = subparsers.add_parser('test', help='全メッセージパターンを出力')
    return parser.parse_args()

def main():
    args = parse_args()
    if args.command == 'once' or args.command is None:
        alert_once()
    elif args.command == 'loop':
        min_sec = args.min
        max_sec = args.max
        count = args.count
        print(f'通知を{min_sec}〜{max_sec}秒間隔で{count if count else "無限"}回表示します')
        try:
            alert_loop(min_interval=min_sec, max_interval=max_sec, count=count)
        except KeyboardInterrupt:
            print('\n通知ループを中断しました')
    elif args.command == 'test':
        for msg in CAFFEINE_MESSAGES:
            title = msg['title']
            now = time.strftime('%H:%M')
            body = msg['body'].replace('{time}', now)
            send_terminal_message(title, body)
    else:
        print('コマンドが不明です')

if __name__ == '__main__':
    main()
