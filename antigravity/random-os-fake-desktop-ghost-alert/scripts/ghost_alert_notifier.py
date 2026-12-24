import sys
import argparse
import random
import time
import threading
import platform
from datetime import datetime

try:
    from plyer import notification
except ImportError:
    notification = None

GHOST_MESSAGES = [
    "あなたのデスクトップ上で未確認の影が動いています。",
    "ファイル名が勝手に変わる気配を感知しました。",
    "カーソルが自律行動を始める予兆を検知。",
    "予期せぬウィンドウの出現にご注意ください。",
    "システム時刻が深夜に巻き戻る恐れがあります。",
    "保存したはずのファイルが一時的に消失する可能性があります。",
    "マウスが勝手に踊り出す恐れがあります。",
    "ウィンドウが自動的に最小化される予兆を検知。",
    "謎のプロセスが起動する気配を感知しました。",
    "スクリーンショットが勝手に保存されるかもしれません。",
    "キーボード入力が幽霊化する恐れがあります。",
    "デスクトップのアイコンが勝手に並び替えられる予兆を検知。",
    "仮想メモリに未確認の存在を検出しました。",
    "タスクバーが消失する可能性があります。",
    "未保存のドキュメントが自動的に閉じられるかもしれません。"
]

NOTIFY_TITLE = "[OS公式警告]"

LOG_FILE = ".ghost_alert_log.txt"


def show_notification(message):
    if notification:
        notification.notify(
            title=NOTIFY_TITLE,
            message=message,
            timeout=7
        )
    else:
        # Fallback: print to terminal
        print(f"{NOTIFY_TITLE} {message}")


def log_alert(message):
    try:
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(f"{datetime.now().isoformat()} {message}\n")
    except Exception as e:
        pass  # ログ失敗時は無視


def random_alert():
    message = random.choice(GHOST_MESSAGES)
    show_notification(message)
    log_alert(message)


def alert_daemon(interval_min=300, interval_max=900):
    while True:
        wait = random.randint(interval_min, interval_max)
        time.sleep(wait)
        random_alert()


def list_alerts():
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        for line in lines:
            print(line.strip())
    except FileNotFoundError:
        print("ログファイルが存在しません。まだ警告が発動していません。")


def summary_alerts():
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        print(f"警告発動回数: {len(lines)}")
        if lines:
            print("最新の警告:")
            print(lines[-1].strip())
    except FileNotFoundError:
        print("ログファイルが存在しません。")


def trigger_alert():
    random_alert()


def main():
    parser = argparse.ArgumentParser(description='random-os-fake-desktop-ghost-alert')
    subparsers = parser.add_subparsers(dest='command', help='サブコマンド')

    parser_daemon = subparsers.add_parser('daemon', help='定期的に心霊警告を発動')
    parser_daemon.add_argument('--min', type=int, default=300, help='最短間隔(秒)')
    parser_daemon.add_argument('--max', type=int, default=900, help='最長間隔(秒)')

    subparsers.add_parser('once', help='1回だけ心霊警告を発動')
    subparsers.add_parser('list', help='過去の警告ログを表示')
    subparsers.add_parser('summary', help='警告発動回数と最新警告を表示')

    args = parser.parse_args()

    if args.command == 'daemon':
        print(f"心霊警告デーモンを開始します (間隔: {args.min}-{args.max}秒)...")
        try:
            alert_daemon(interval_min=args.min, interval_max=args.max)
        except KeyboardInterrupt:
            print("\nデーモンを終了します。")
    elif args.command == 'once':
        trigger_alert()
    elif args.command == 'list':
        list_alerts()
    elif args.command == 'summary':
        summary_alerts()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
