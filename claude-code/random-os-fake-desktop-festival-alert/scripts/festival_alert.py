import sys
import argparse
import random
import time
import os
import platform
from threading import Thread

# OS通知用（Windows/macOS/Linux対応）
def send_desktop_notification(title, message):
    system = platform.system()
    try:
        if system == 'Darwin':
            # macOS
            os.system(f'''osascript -e 'display notification "{message}" with title "{title}"' ''')
        elif system == 'Linux':
            # Linux (notify-send)
            os.system(f'notify-send "{title}" "{message}"')
        elif system == 'Windows':
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast(title, message, duration=5)
            except ImportError:
                print("[警告] win10toastがインストールされていません。pip install win10toast で導入してください。\n")
                print(f"{title}: {message}")
        else:
            print(f"{title}: {message}")
    except Exception as e:
        print(f"通知失敗: {e}\n{title}: {message}")

FESTIVAL_MESSAGES = [
    {
        'title': 'OS公式通知',
        'message': 'デスクトップ祭り開催！\n本日21時より「仮想神輿パレード」モードが有効になります。全ユーザーはデスクトップ壁紙を提灯柄に変更推奨。'
    },
    {
        'title': 'OS公式通知',
        'message': '本日は「ファイル名盆踊り」推奨日です。全てのファイル名に「-matsuri」を付けると吉。'
    },
    {
        'title': 'OS公式通知',
        'message': '祭囃子モードON！ターミナルで「yatai start」と打つと何も起きません。'
    },
    {
        'title': 'OS公式通知',
        'message': 'デスクトップ全体に「やぐら」設置推奨。設置しても何も起きません。'
    },
    {
        'title': 'OS公式通知',
        'message': '仮想屋台ストリート開通！「okonomiyaki.exe」は見つかりませんでした。'
    },
    {
        'title': 'OS公式通知',
        'message': '全ウィンドウに「うちわ」アイコン追加推奨。実装予定はありません。'
    },
    {
        'title': 'OS公式通知',
        'message': '本日限定「デスクトップ花火大会」開催。画面に花火は打ち上がりません。'
    },
    {
        'title': 'OS公式通知',
        'message': '祭りBGM推奨: ターミナルで「play matsuri.mp3」と入力しても何も再生されません。'
    },
    {
        'title': 'OS公式通知',
        'message': '仮想たこ焼き配布中。受け取り方法はありません。'
    },
    {
        'title': 'OS公式通知',
        'message': '「全ファイル名にちょうちん装飾推奨」本当に何も起きません。'
    }
]

TRIGGER_KEYWORDS = ['祭り', 'デスクトップ', '通知', 'matsuri', 'festival', 'alert', '盆踊り', '神輿']

LOG_FILE = os.path.expanduser('~/.festival_alert_log')

# ログ保存
def log_alert(title, message):
    ts = time.strftime('%Y-%m-%d %H:%M:%S')
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f'[{ts}] {title}: {message}\n')

# 通知本体
def trigger_alert():
    msg = random.choice(FESTIVAL_MESSAGES)
    send_desktop_notification(msg['title'], msg['message'])
    print(f"[{msg['title']}] {msg['message']}")
    log_alert(msg['title'], msg['message'])

# CLIサブコマンド: log閲覧
def show_log(limit=10):
    if not os.path.exists(LOG_FILE):
        print('通知履歴はまだありません。')
        return
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for line in lines[-limit:]:
        print(line.strip())

# CLIサブコマンド: 履歴クリア
def clear_log():
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
        print('通知履歴を削除しました。')
    else:
        print('履歴ファイルは存在しません。')

# キーワード検知（標準入力監視）
def keyword_watcher():
    print('キーワード監視モード開始（Ctrl+Cで終了）')
    try:
        while True:
            line = sys.stdin.readline()
            if not line:
                break
            for kw in TRIGGER_KEYWORDS:
                if kw in line:
                    trigger_alert()
                    break
    except KeyboardInterrupt:
        print('\n監視モード終了')

# 明示呼び出し用
def main():
    parser = argparse.ArgumentParser(description='random-os-fake-desktop-festival-alert')
    subparsers = parser.add_subparsers(dest='command')

    parser_alert = subparsers.add_parser('alert', help='即時祭り通知を表示')
    parser_log = subparsers.add_parser('log', help='通知履歴を表示')
    parser_log.add_argument('--limit', type=int, default=10, help='表示件数')
    parser_clear = subparsers.add_parser('clear', help='通知履歴を削除')
    parser_watch = subparsers.add_parser('watch', help='標準入力からキーワード監視')

    args = parser.parse_args()
    if args.command == 'alert' or args.command is None:
        trigger_alert()
    elif args.command == 'log':
        show_log(args.limit)
    elif args.command == 'clear':
        clear_log()
    elif args.command == 'watch':
        keyword_watcher()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
