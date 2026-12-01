import random
import time
import argparse
import os
import sys
import platform
from datetime import datetime, timedelta

LOG_FILE = os.path.expanduser('~/.os_fake_celebrity_birthday.log')

CELEBRITY_TEMPLATES = [
    '伝説のバグ退治師・{name}の誕生日です。皆で祝福しましょう！',
    '今日は第{gen}世代AIの名機・{name}の誕生日。記念にバグを1つ直しましょう。',
    'OS公式キャラクター・{name}(仮)の誕生日です。お祝いの再起動を！',
    '世界的コード詠唱者・{name}の誕生日です。',
    '仮想空間の伝説、デバッグ仙人・{name}の誕生日！',
    '{name}（謎のOS開発者）の生誕祭です。',
    '本日、{name}記念日。祝・{name}！',
    '今日は幻のソフトウェア「{name}」のリリース記念日です。',
    'OS界のレジェンド・{name}の誕生日をお祝いしましょう。',
    'AI研究の巨星・{name}の誕生日です。'
]

FAKE_NAMES = [
    '田中バグ蔵', 'コーディンX', 'メモリィちゃん', 'アルゴリズム山田',
    'サイバー松本', 'バーチャル佐藤', 'エラー木村', 'デバッグ仙人',
    'ハッシュ関数子', 'スタック井上', 'ループ中村', 'ポイン太',
    'コンパイル鈴木', 'バイナリ高橋', 'プロセス森田', 'パッチ小林',
    'クラウド春日', 'AI田村', 'リリース加藤', 'アップデート渡辺'
]

def random_celebrity_message():
    template = random.choice(CELEBRITY_TEMPLATES)
    name = random.choice(FAKE_NAMES)
    gen = random.randint(3, 9)
    return template.format(name=name, gen=gen)

def log_notification(msg):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f'[{timestamp}] {msg}\n')

def send_desktop_notification(msg):
    system = platform.system()
    try:
        if system == 'Linux':
            # Use notify-send
            os.system(f'notify-send "謎の誕生日通知" "{msg}"')
        elif system == 'Darwin':
            # Use osascript
            script = f'display notification "{msg}" with title "謎の誕生日通知"'
            os.system(f'osascript -e \'{script}\'')
        else:
            # Fallback: terminal output only
            print(f'[通知] {msg}')
    except Exception as e:
        print(f'[通知] {msg} (デスクトップ通知失敗: {e})')

def notify():
    msg = random_celebrity_message()
    log_notification(msg)
    try:
        send_desktop_notification(msg)
    except Exception:
        print(f'[通知] {msg}')
    print(f'[通知] {msg}')

def list_log(n=10):
    if not os.path.exists(LOG_FILE):
        print('通知履歴がありません。')
        return
    with open(LOG_FILE, encoding='utf-8') as f:
        lines = f.readlines()
    print('--- 過去の誕生日通知履歴 ---')
    for line in lines[-n:]:
        print(line.strip())

def summary():
    if not os.path.exists(LOG_FILE):
        print('通知履歴がありません。')
        return
    with open(LOG_FILE, encoding='utf-8') as f:
        lines = f.readlines()
    names = {}
    for line in lines:
        for name in FAKE_NAMES:
            if name in line:
                names[name] = names.get(name, 0) + 1
    print('--- 通知された有名人ランキング ---')
    for name, count in sorted(names.items(), key=lambda x: -x[1]):
        print(f'{name}: {count}回')

def auto_notify_loop(min_interval=1800, max_interval=7200):
    print('自動誕生日通知モード開始 (Ctrl+Cで終了)')
    try:
        while True:
            interval = random.randint(min_interval, max_interval)
            time.sleep(interval)
            notify()
    except KeyboardInterrupt:
        print('\n自動通知を終了しました。')

def main():
    parser = argparse.ArgumentParser(description='謎のOS有名人誕生日通知スクリプト')
    subparsers = parser.add_subparsers(dest='command')

    parser_notify = subparsers.add_parser('notify', help='今すぐ誕生日通知を表示')
    parser_log = subparsers.add_parser('log', help='過去の通知履歴を表示')
    parser_log.add_argument('-n', type=int, default=10, help='表示する履歴件数')
    parser_summary = subparsers.add_parser('summary', help='通知された有名人の集計')
    parser_auto = subparsers.add_parser('auto', help='一定時間ごとに自動通知')
    parser_auto.add_argument('--min', type=int, default=1800, help='最小通知間隔(秒)')
    parser_auto.add_argument('--max', type=int, default=7200, help='最大通知間隔(秒)')

    args = parser.parse_args()

    if args.command == 'notify':
        notify()
    elif args.command == 'log':
        list_log(args.n)
    elif args.command == 'summary':
        summary()
    elif args.command == 'auto':
        auto_notify_loop(args.min, args.max)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
