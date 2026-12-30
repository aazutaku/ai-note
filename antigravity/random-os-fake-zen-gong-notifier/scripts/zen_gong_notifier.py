import sys
import argparse
import random
import time
import os
from threading import Thread

try:
    from plyer import notification
except ImportError:
    notification = None

ZEN_PHRASES = [
    '今こそ一息、無の境地へ',
    '考えるな、感じろ',
    'バグもまた人生',
    'あなたのコードはあなたの心',
    '静寂の中に答えあり',
    'エラーは悟りへの道',
    '一行書くごとに一歩進む',
    '動かぬコードもまた美しい',
    '思考を止めよ、感じよ',
    '禅はバグを恐れない',
    '今、ここに集中せよ',
    '全ての関数は無に帰す',
    '最適化は執着なり',
    'デバッグは心の鏡',
    '変数もまた流転する',
    'OSの鐘は静かに鳴る',
    'リファクタリングは無常',
    '一度きりのコンパイル',
    'ログに真実あり',
    '禅問答のようなエラー',
]

NOTIFY_TITLE = 'OS Zen Gong'


def play_gong_sound():
    # OS標準の通知音を鳴らす (簡易実装)
    if sys.platform.startswith('darwin'):
        os.system('afplay /System/Library/Sounds/Glass.aiff')
    elif sys.platform.startswith('win'):
        import winsound
        winsound.MessageBeep()
    elif sys.platform.startswith('linux'):
        os.system('paplay /usr/share/sounds/freedesktop/stereo/complete.oga 2>/dev/null || aplay /usr/share/sounds/alsa/Front_Center.wav 2>/dev/null || echo "[GONG]"')
    else:
        print('[GONG]')


def notify_desktop(message):
    if notification:
        notification.notify(
            title=NOTIFY_TITLE,
            message=message,
            app_name='Zen Gong Notifier',
            timeout=5
        )
    else:
        print('[WARN] plyerがインストールされていません。デスクトップ通知はスキップされます。')


def print_terminal(message):
    print(f'[OS Zen Gong] {message}')


def zen_gong_once():
    phrase = random.choice(ZEN_PHRASES)
    Thread(target=play_gong_sound, daemon=True).start()
    print_terminal(phrase)
    notify_desktop(phrase)


def log_event(phrase):
    log_path = os.path.expanduser('~/.zen_gong_notifier.log')
    with open(log_path, 'a', encoding='utf-8') as f:
        f.write(f'{time.strftime("%Y-%m-%d %H:%M:%S")} {phrase}\n')


def list_log():
    log_path = os.path.expanduser('~/.zen_gong_notifier.log')
    if not os.path.exists(log_path):
        print('No log found.')
        return
    with open(log_path, 'r', encoding='utf-8') as f:
        print(f.read())


def summary_log():
    log_path = os.path.expanduser('~/.zen_gong_notifier.log')
    if not os.path.exists(log_path):
        print('No log found.')
        return
    counts = {}
    with open(log_path, 'r', encoding='utf-8') as f:
        for line in f:
            for phrase in ZEN_PHRASES:
                if phrase in line:
                    counts[phrase] = counts.get(phrase, 0) + 1
    print('Zen Gong Phrase Frequency:')
    for phrase, count in sorted(counts.items(), key=lambda x: -x[1]):
        print(f'{phrase}: {count}回')


def main():
    parser = argparse.ArgumentParser(description='OS Zen Gong Notifier')
    subparsers = parser.add_subparsers(dest='command')

    parser_once = subparsers.add_parser('once', help='ランダムな禅の鐘通知を1回発動')
    parser_log = subparsers.add_parser('log', help='通知履歴を表示')
    parser_summary = subparsers.add_parser('summary', help='通知フレーズの集計')

    args = parser.parse_args()

    if args.command == 'once' or args.command is None:
        phrase = random.choice(ZEN_PHRASES)
        Thread(target=play_gong_sound, daemon=True).start()
        print_terminal(phrase)
        notify_desktop(phrase)
        log_event(phrase)
    elif args.command == 'log':
        list_log()
    elif args.command == 'summary':
        summary_log()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
