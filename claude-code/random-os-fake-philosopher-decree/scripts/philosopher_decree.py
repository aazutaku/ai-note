import random
import argparse
import sys
import time
import os
from datetime import datetime, timedelta

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

PHILOSOPHERS = [
    "ソクラテス",
    "プラトン",
    "アリストテレス",
    "カント",
    "ニーチェ",
    "デカルト",
    "ハイデガー",
    "スピノザ",
    "ヒューム",
    "ウィトゲンシュタイン",
    "ラッセル",
    "サルトル",
    "ヘーゲル"
]

OS_TERMS = [
    ("Ctrl+Z", "人生の一時停止である。"),
    ("sudo", "意志の力である。"),
    ("ファイルシステム", "イデア界の影にすぎない。"),
    ("バグ", "現象界の産物なり。"),
    ("プロセス", "存在である。"),
    ("カーネル", "純粋理性の核なり。"),
    ("シグナル", "運命の呼び声である。"),
    ("デーモン", "無意識の働きである。"),
    ("パーミッション", "自由の条件である。"),
    ("リブート", "永劫回帰である。"),
    ("ls", "現象の可視化である。"),
    ("rm", "無への回帰である。"),
    ("grep", "真理の探求である。")
]

PREFIXES = [
    "{philosopher}曰く：{os_term}{decree}",
    "{philosopher}より：{os_term}{decree}",
    "{philosopher}は語る：{os_term}{decree}",
    "{philosopher}の勅令：{os_term}{decree}",
    "{philosopher}の洞察：{os_term}{decree}"
]

LOG_FILE = os.path.expanduser("~/.philosopher_decree.log")


def generate_decree():
    philosopher = random.choice(PHILOSOPHERS)
    os_term, decree = random.choice(OS_TERMS)
    pattern = random.choice(PREFIXES)
    return pattern.format(philosopher=philosopher, os_term=os_term, decree=decree)


def notify_decree(decree, use_desktop=True):
    title = "哲学的OS通知"
    if use_desktop and PLYER_AVAILABLE:
        try:
            notification.notify(
                title=title,
                message=decree,
                app_name="Philosopher Decree",
                timeout=8
            )
        except Exception as e:
            print(f"[通知失敗] {e}")
    print(f"[{title}] {decree}")


def log_decree(decree):
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"{datetime.now().isoformat()} {decree}\n")


def list_log(limit=10):
    if not os.path.exists(LOG_FILE):
        print("通知履歴がありません。")
        return
    with open(LOG_FILE, encoding='utf-8') as f:
        lines = f.readlines()
        for line in lines[-limit:]:
            print(line.strip())


def summary_log():
    if not os.path.exists(LOG_FILE):
        print("通知履歴がありません。")
        return
    count = 0
    philosophers = set()
    with open(LOG_FILE, encoding='utf-8') as f:
        for line in f:
            count += 1
            for p in PHILOSOPHERS:
                if p in line:
                    philosophers.add(p)
    print(f"通知総数: {count}")
    print(f"登場した哲学者: {', '.join(sorted(philosophers))}")


def main():
    parser = argparse.ArgumentParser(description="哲学者OS勅令通知スクリプト")
    subparsers = parser.add_subparsers(dest="command")

    parser_run = subparsers.add_parser('run', help="定期的に哲学的通知を発火")
    parser_run.add_argument('--interval', type=int, default=1800, help="通知間隔(秒)")
    parser_run.add_argument('--count', type=int, default=0, help="通知回数(0で無限)")
    parser_run.add_argument('--no-desktop', action='store_true', help="デスクトップ通知を無効化")
    parser_run.add_argument('--log', action='store_true', help="通知内容をログ保存")

    parser_once = subparsers.add_parser('once', help="1回だけ哲学的通知を発火")
    parser_once.add_argument('--no-desktop', action='store_true')
    parser_once.add_argument('--log', action='store_true')

    parser_list = subparsers.add_parser('list', help="通知履歴を表示")
    parser_list.add_argument('--limit', type=int, default=10)

    parser_summary = subparsers.add_parser('summary', help="通知履歴のサマリ表示")

    args = parser.parse_args()

    if args.command == 'run':
        i = 0
        try:
            while args.count == 0 or i < args.count:
                decree = generate_decree()
                notify_decree(decree, use_desktop=not args.no_desktop)
                if args.log:
                    log_decree(decree)
                i += 1
                if args.count == 0 or i < args.count:
                    time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\n[終了] キーボード割り込みにより停止しました。")
    elif args.command == 'once':
        decree = generate_decree()
        notify_decree(decree, use_desktop=not args.no_desktop)
        if args.log:
            log_decree(decree)
    elif args.command == 'list':
        list_log(limit=args.limit)
    elif args.command == 'summary':
        summary_log()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
