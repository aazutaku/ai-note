import sys
import random
import argparse
import os
import platform
import subprocess
from datetime import datetime

FORTUNES = [
    {'luck': '大吉（動作安定）', 'dev_luck': '今日はバグが減る日です'},
    {'luck': '中吉（警告少々）', 'dev_luck': 'レビューが通りやすい日です'},
    {'luck': '小吉（警告1件）', 'dev_luck': 'テストが通りやすい日です'},
    {'luck': '末吉（依存関係注意）', 'dev_luck': '依存パッケージの更新注意'},
    {'luck': '凶（バグ召喚）', 'dev_luck': 'コメントを書きすぎ注意'},
    {'luck': '大凶（OSクラッシュ）', 'dev_luck': '今日は早めに帰りましょう'},
]

LUCKY_ITEMS = [
    'USB扇風機', 'ねじれたHDMIケーブル', '謎のシール', '壊れたマウス',
    'カフェイン錠剤', '未開封のLANケーブル', '古いフロッピー', '空のペットボトル',
    '青い付箋', '消えかけたマーカー', '謎のネジ', 'バグ型キーホルダー',
]

LUCKY_LANGS = [
    'Brainfuck', 'COBOL', 'Perl', 'Haskell', 'Rust', 'Go', 'Visual Basic',
    'Prolog', 'Scala', 'Ruby', 'Python', 'JavaScript', 'TypeScript',
]

HISTORY_FILE = os.path.expanduser('~/.os_fortune_teller_history')


def random_fortune():
    fortune = random.choice(FORTUNES)
    item = random.choice(LUCKY_ITEMS)
    lang = random.choice(LUCKY_LANGS)
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    msg = (
        f"[OS公式コミット占い]\n"
        f"本日の運勢: {fortune['luck']}\n"
        f"ラッキーアイテム: {item}\n"
        f"開運コード言語: {lang}\n"
        f"開発運: {fortune['dev_luck']}\n"
        f"({now})"
    )
    return msg


def show_notification(msg):
    system = platform.system()
    title = "OS公式コミット占い"
    body = '\n'.join(msg.split('\n')[1:])
    try:
        if system == 'Linux':
            subprocess.run(['notify-send', title, body], check=False)
        elif system == 'Darwin':
            osa_cmd = f'display notification "{body}" with title "{title}"'
            subprocess.run(['osascript', '-e', osa_cmd], check=False)
        else:
            try:
                from plyer import notification
                notification.notify(title=title, message=body)
            except ImportError:
                print("plyerが見つかりません。通知は標準出力のみです。")
    except Exception as e:
        print(f"通知エラー: {e}")


def save_history(msg):
    try:
        with open(HISTORY_FILE, 'a', encoding='utf-8') as f:
            f.write(msg + '\n---\n')
    except Exception as e:
        print(f"履歴保存エラー: {e}")


def list_history(limit=5):
    if not os.path.exists(HISTORY_FILE):
        print("履歴ファイルがありません。")
        return
    with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
        entries = f.read().strip().split('---')
        entries = [e.strip() for e in entries if e.strip()]
        for entry in entries[-limit:]:
            print(entry)
            print('---')


def summary():
    if not os.path.exists(HISTORY_FILE):
        print("履歴ファイルがありません。")
        return
    with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
        data = f.read().strip().split('---')
        total = len([d for d in data if d.strip()])
        print(f"累計{total}回の占いを実施しました。")


def main():
    parser = argparse.ArgumentParser(description='OS公式コミット占い通知')
    subparsers = parser.add_subparsers(dest='command')

    parser_log = subparsers.add_parser('log', help='新しい占いを表示')
    parser_list = subparsers.add_parser('list', help='履歴を表示')
    parser_list.add_argument('--limit', type=int, default=5, help='表示件数')
    parser_summary = subparsers.add_parser('summary', help='履歴サマリ')

    args = parser.parse_args()

    if args.command == 'log' or args.command is None:
        msg = random_fortune()
        print(msg)
        show_notification(msg)
        save_history(msg)
    elif args.command == 'list':
        list_history(limit=args.limit)
    elif args.command == 'summary':
        summary()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
