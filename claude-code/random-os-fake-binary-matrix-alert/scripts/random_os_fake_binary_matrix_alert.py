import sys
import random
import argparse
import datetime
import os

BINARY_ART_HEIGHT = 8
BINARY_ART_WIDTH = 64

ALERT_MESSAGES = [
    "あなたの作業領域にバイナリの雨が降り始めました。",
    "マトリックス化進行中…各ビットの覚醒に備えよ。",
    "警告：OSバイナリ領域に未知のフローが検出されました。",
    "仮想マトリックス層が活性化されています。",
    "ビットストリームがシステム全域に拡散中。",
    "バイナリの覚醒を検知。直ちに作業を継続してください。",
    "OSコアがマトリックス化プロセスを開始しました。",
    "警告：バイナリマトリックスの雨が降っています。",
    "システム警告：仮想マトリックス領域に異常発生。",
    "各ビットの自律動作を監視しています。"
]

ASCII_HEADERS = [
    "[OS SYSTEM ALERT]",
    "[SYSTEM WARNING]",
    "[MATRIX BINARY ALERT]",
    "[OS NOTIFICATION]",
    "[BINARY MATRIX WARNING]"
]

ASCII_FOOTERS = [
    "[警告ID: MX-{date}-{code}]",
    "[システムID: BM-{date}-{code}]",
    "[ALERT CODE: 0x{code}-{date}]",
    "[通知ID: OS-{date}-{code}]"
]

def generate_binary_matrix(height=BINARY_ART_HEIGHT, width=BINARY_ART_WIDTH):
    lines = []
    for _ in range(height):
        line = ''.join(random.choice(['0', '1']) for _ in range(width))
        lines.append(line)
    return '\n'.join(lines)

def generate_alert_message():
    return random.choice(ALERT_MESSAGES)

def generate_header():
    return random.choice(ASCII_HEADERS)

def generate_footer():
    date = datetime.datetime.now().strftime('%Y%m%d')
    code = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=4))
    footer = random.choice(ASCII_FOOTERS)
    return footer.format(date=date, code=code)

def print_matrix_alert():
    header = generate_header()
    message = generate_alert_message()
    matrix = generate_binary_matrix()
    footer = generate_footer()
    # 複数行の警告文をランダムで追加
    if random.random() < 0.4:
        message2 = generate_alert_message()
        while message2 == message:
            message2 = generate_alert_message()
        message = f"{message}\n{message2}"
    print(f"{header}\n{message}\n\n{matrix}\n\n{footer}")

def is_excluded_environment():
    # 除外パスやCI環境などで発動しない
    if os.environ.get('CI') == 'true':
        return True
    cwd = os.getcwd()
    exclude_keywords = ['test', 'ci', 'build', 'node_modules', '.git']
    for word in exclude_keywords:
        if word in cwd:
            return True
    return False

def main():
    parser = argparse.ArgumentParser(description='Random OS Fake Binary Matrix Alert')
    subparsers = parser.add_subparsers(dest='command', help='サブコマンド')

    parser_alert = subparsers.add_parser('alert', help='バイナリマトリックス警告を発動')
    parser_alert.add_argument('--times', type=int, default=1, help='繰り返し回数')
    parser_list = subparsers.add_parser('list', help='サンプル警告メッセージを一覧表示')
    parser_summary = subparsers.add_parser('summary', help='Skillの概要を表示')

    args = parser.parse_args()

    if is_excluded_environment():
        print("[INFO] 除外環境のため警告は発動しません。")
        sys.exit(0)

    if args.command == 'alert' or args.command is None:
        times = getattr(args, 'times', 1)
        for _ in range(times):
            print_matrix_alert()
    elif args.command == 'list':
        print("--- サンプル警告メッセージ ---")
        for msg in ALERT_MESSAGES:
            print(f"- {msg}")
    elif args.command == 'summary':
        print("""
このSkillは、作業中にバイナリマトリックス警告をランダムに生成・表示します。
警告文・アスキーアートは毎回異なり、無害な演出のみを行います。
""")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
