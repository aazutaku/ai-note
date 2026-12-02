import argparse
import random
import sys
import platform
import subprocess
from datetime import datetime

# OS通知用
try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

ALERTS = [
    {
        'title': 'OS公式タイムトラベル警告',
        'message': 'システム時刻が1985年3月にワープ中です。現代のアプリは一時的に利用できません。',
    },
    {
        'title': '未来干渉アラート',
        'message': '未来からのファイルアクセスが検出されました。対策: 冷静に作業を続けてください。',
    },
    {
        'title': '昭和ファイル名変換通知',
        'message': '全ファイル名が「report昭和60年.txt」形式に自動変換されます（実際の変更はありません）。',
    },
    {
        'title': '時空断裂警告',
        'message': '現在のディレクトリが1972年のUNIX開発現場に転送されました。lsコマンドの挙動に注意してください。',
    },
    {
        'title': '時代遡行エラー',
        'message': 'あなたの操作が平成元年の仕様に巻き戻されました。現代の機能が一時的に無効化されます。',
    },
    {
        'title': '未来OS干渉通知',
        'message': '未来OSからの干渉を検知。ファイル保存時に時空ノイズが発生する可能性があります。',
    },
    {
        'title': '時空ワープ成功',
        'message': 'プロジェクトが2001年のインターネット黎明期に転送されました。Web技術の進化をお楽しみください。',
    },
    {
        'title': '昭和レトロモード発動',
        'message': '全UIがグリーンモニタ風に変更されます（実際の変更はありません）。',
    },
    {
        'title': '未来ファイル名警告',
        'message': 'ファイル名が西暦2100年形式に自動変換されます（実際の変更はありません）。',
    },
    {
        'title': '時空監査ログ',
        'message': '本日の作業はすべて時空監査ログに記録されました（ジョーク通知です）。',
    },
]

LOG_FILE = '.time_travel_alert.log'


def random_alert():
    alert = random.choice(ALERTS)
    return alert


def show_terminal_alert(alert):
    print(f"\n[{alert['title']}]\n{alert['message']}\n")


def show_desktop_notification(alert):
    if not PLYER_AVAILABLE:
        return False
    try:
        notification.notify(
            title=alert['title'],
            message=alert['message'],
            app_name='TimeTravelAlert',
            timeout=6
        )
        return True
    except Exception:
        return False


def log_alert(alert):
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"{now}\t{alert['title']}\t{alert['message']}\n")


def list_logs():
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            if not lines:
                print("ログはまだありません。")
                return
            print("--- タイムトラベル警告ログ ---")
            for line in lines[-20:]:
                print(line.strip())
    except FileNotFoundError:
        print("ログファイルが存在しません。")


def summary_logs():
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            print(f"合計 {len(lines)} 件の警告が記録されています。")
            counts = {}
            for line in lines:
                parts = line.strip().split('\t')
                if len(parts) >= 2:
                    title = parts[1]
                    counts[title] = counts.get(title, 0) + 1
            print("--- 警告タイトル別集計 ---")
            for title, cnt in sorted(counts.items(), key=lambda x: -x[1]):
                print(f"{title}: {cnt}回")
    except FileNotFoundError:
        print("ログファイルが存在しません。")


def main():
    parser = argparse.ArgumentParser(description='OSタイムトラベル警告スキル')
    subparsers = parser.add_subparsers(dest='command')

    # サブコマンド: alert
    parser_alert = subparsers.add_parser('alert', help='ランダムなタイムトラベル警告を表示')
    parser_alert.add_argument('--desktop', action='store_true', help='デスクトップ通知も送信')

    # サブコマンド: log
    parser_log = subparsers.add_parser('log', help='警告ログを表示')

    # サブコマンド: summary
    parser_summary = subparsers.add_parser('summary', help='警告ログの集計を表示')

    args = parser.parse_args()

    if args.command == 'alert' or args.command is None:
        alert = random_alert()
        show_terminal_alert(alert)
        if args.command == 'alert' and args.desktop:
            if not show_desktop_notification(alert):
                print("デスクトップ通知の送信に失敗しました (plyer未導入または非対応OS)。")
        log_alert(alert)
    elif args.command == 'log':
        list_logs()
    elif args.command == 'summary':
        summary_logs()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
