import os
import sys
import time
import random
import argparse
import platform
from datetime import datetime, timedelta

# OSごとの通知API
try:
    if platform.system() == 'Darwin':
        import subprocess
    elif platform.system() == 'Windows':
        from win10toast import ToastNotifier
    else:
        import subprocess
except ImportError:
    pass

LOG_PATH = os.path.expanduser('~/.os_fake_celebrity_birthday.log')

FAKE_CELEBRITIES = [
    {'name': '田中バグ蔵', 'title': '伝説のバグ退治師', 'age': 42, 'desc': '彼のコードレビューは今も語り草。'},
    {'name': 'コーディンX', 'title': '第7世代AIの名機', 'age': None, 'desc': '開発現場に革命をもたらしました。'},
    {'name': 'サポリーナ', 'title': 'OS公式サポート妖精', 'age': None, 'desc': 'サポートチャットの守護神。'},
    {'name': 'RAM川柳郎', 'title': '世界初の仮想メモリ詩人', 'age': 88, 'desc': '「swapにも詩心を」'},
    {'name': 'ポインター', 'title': '伝説のデバッグ犬', 'age': 3, 'desc': 'バグの匂いを嗅ぎ分ける。'},
    {'name': 'NULL山田', 'title': '消えた変数の亡霊', 'age': None, 'desc': '参照されることなき人生。'},
    {'name': 'ループ田', 'title': '無限ループの魔術師', 'age': 27, 'desc': 'breakを知らない男。'},
    {'name': 'シンタックス・エラー', 'title': '構文界の反逆者', 'age': None, 'desc': '彼女の登場で全てが止まる。'},
    {'name': 'バイナリ鈴木', 'title': '16進数の伝道師', 'age': 16, 'desc': '0x10回目の誕生日。'},
    {'name': 'デフォルト佐々木', 'title': '初期値の守護者', 'age': 0, 'desc': '何も設定しなくても大丈夫。'},
]

MESSAGES = [
    '本日、{title}・{name}さん{age_str}の誕生日です。{desc}',
    '今日は{title}・{name}の誕生日です。{desc}',
    '{title}・{name}の記念日を祝います。{desc}',
    '祝！{title}・{name}さん{age_str}の誕生日。{desc}',
    '本日は{title}・{name}記念日。{desc}',
]


def pick_celebrity():
    celeb = random.choice(FAKE_CELEBRITIES)
    age_str = ''
    if celeb['age'] is not None:
        age_str = f'(享年{celeb["age"]})' if celeb['age'] > 0 else ''
    return {
        'name': celeb['name'],
        'title': celeb['title'],
        'age_str': age_str,
        'desc': celeb['desc']
    }

def generate_message():
    celeb = pick_celebrity()
    msg_tpl = random.choice(MESSAGES)
    msg = msg_tpl.format(**celeb)
    return msg

def log_message(msg):
    with open(LOG_PATH, 'a', encoding='utf-8') as f:
        f.write(f"[{datetime.now().isoformat()}] {msg}\n")

def send_notification(msg):
    sys_os = platform.system()
    if sys_os == 'Darwin':
        try:
            subprocess.run(['osascript', '-e', f'display notification "{msg}" with title "誕生日通知"'], check=True)
        except Exception as e:
            print(f"[通知失敗] {e}")
    elif sys_os == 'Windows':
        try:
            toaster = ToastNotifier()
            toaster.show_toast("誕生日通知", msg, duration=8)
        except Exception as e:
            print(f"[通知失敗] {e}")
    else:  # Linux
        try:
            subprocess.run(['notify-send', '誕生日通知', msg], check=True)
        except Exception as e:
            print(f"[通知失敗] {e}")
    print(f"[通知] {msg}")

def show_history(limit=10):
    if not os.path.exists(LOG_PATH):
        print("履歴がありません。")
        return
    with open(LOG_PATH, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for line in lines[-limit:]:
        print(line.strip())

def clear_history():
    if os.path.exists(LOG_PATH):
        os.remove(LOG_PATH)
        print("履歴を削除しました。")
    else:
        print("履歴ファイルがありません。")

def idle_detector(idle_minutes=30):
    """
    一定時間無操作なら通知を出す。Linux/macOS: xprintidle, Windows: pywin32等が必要
    ここでは簡易的にタイマーのみ。
    """
    print(f"{idle_minutes}分ごとに自動通知します。Ctrl+Cで終了。")
    try:
        while True:
            time.sleep(idle_minutes * 60)
            msg = generate_message()
            log_message(msg)
            send_notification(msg)
    except KeyboardInterrupt:
        print("\n自動通知を終了します。")

def main():
    parser = argparse.ArgumentParser(description='謎の有名人誕生日通知スキル')
    subparsers = parser.add_subparsers(dest='command')

    parser_notify = subparsers.add_parser('notify', help='今すぐ誕生日通知を表示')
    parser_history = subparsers.add_parser('history', help='通知履歴を表示')
    parser_history.add_argument('--limit', type=int, default=10, help='表示件数')
    parser_clear = subparsers.add_parser('clear', help='通知履歴を削除')
    parser_idle = subparsers.add_parser('idle', help='無操作時に自動通知')
    parser_idle.add_argument('--minutes', type=int, default=30, help='無操作判定時間(分)')

    args = parser.parse_args()

    if args.command == 'notify' or args.command is None:
        msg = generate_message()
        log_message(msg)
        send_notification(msg)
    elif args.command == 'history':
        show_history(args.limit)
    elif args.command == 'clear':
        clear_history()
    elif args.command == 'idle':
        idle_detector(args.minutes)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
