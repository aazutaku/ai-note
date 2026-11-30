import random
import sys
import argparse
import platform
import subprocess
import time

QUANTUM_MESSAGES = [
    "観測者が増えるとバグも増えます。",
    "あなたの作業状態は同時に完了・未完了です。",
    "このバグは観測するまで存在しません。",
    "シュレディンガーのコミット：pushするまで成功か失敗かは未確定です。",
    "同時に2つのバージョンが動作しています（たぶん）。",
    "未確定なデバッグ状態が観測されました。",
    "量子もつれによる依存関係エラーが発生しました。",
    "観測前のテスト結果は未定義です。",
    "あなたのIDEは同時に開発中・放置中です。",
    "バグの存在は観測者依存です。",
    "量子重ね合わせ：同じファイルが2つの場所に存在します。",
    "観測されないログは存在しないのと同じです。",
    "状態関数が崩壊しました。作業をやり直してください。",
    "未観測のプロセスが暴走中です。",
    "この警告自体が未確定です。",
    "シュレディンガーのバグ：修正されているかは観測次第。",
    "量子ゆらぎにより設定ファイルが変動しました。",
    "観測者の数だけ状態が分岐します。",
    "あなたの作業は同時に成功・失敗しています。",
    "量子ノイズが検出されました。再試行してください。"
]

NOTIFY_COMMANDS = {
    'Darwin': ['osascript', '-e', 'display notification "{msg}" with title "OS Quantum Enigma Alert"'],
    'Linux': ['notify-send', 'OS Quantum Enigma Alert', '{msg}'],
    'Windows': None  # WindowsはPythonで直接通知
}


def random_message():
    return random.choice(QUANTUM_MESSAGES)


def print_terminal_alert(message):
    print("[OS Quantum Enigma Alert]")
    print(message)
    print()


def send_os_notification(message):
    system = platform.system()
    cmd_tpl = NOTIFY_COMMANDS.get(system)
    if cmd_tpl is None and system == 'Windows':
        try:
            from win10toast import ToastNotifier
            toaster = ToastNotifier()
            toaster.show_toast("OS Quantum Enigma Alert", message, duration=5)
            return True
        except ImportError:
            return False
    elif cmd_tpl:
        cmd = [part.format(msg=message) for part in cmd_tpl]
        try:
            subprocess.run(cmd, check=True)
            return True
        except Exception:
            return False
    return False


def alert(count=1, interval=0, notify=False):
    for _ in range(count):
        msg = random_message()
        if notify:
            ok = send_os_notification(msg)
            if not ok:
                print_terminal_alert(msg)
        else:
            print_terminal_alert(msg)
        if interval > 0 and _ != count - 1:
            time.sleep(interval)


def list_messages():
    for idx, msg in enumerate(QUANTUM_MESSAGES, 1):
        print(f"{idx:2d}: {msg}")


def summary():
    print(f"Quantum Enigma Alert: {len(QUANTUM_MESSAGES)}種類の量子ジョーク通知を収録しています。")
    print("ランダム発動、OS通知・ターミナル出力両対応。通知内容は毎回異なります。")


def parse_args():
    parser = argparse.ArgumentParser(description='OS Quantum Enigma Alert - 完全に意味不明な量子ジョーク通知')
    subparsers = parser.add_subparsers(dest='command')

    parser_alert = subparsers.add_parser('alert', help='量子エニグマ警告をランダム通知')
    parser_alert.add_argument('-n', '--number', type=int, default=1, help='通知回数')
    parser_alert.add_argument('-i', '--interval', type=float, default=0, help='通知間隔(秒)')
    parser_alert.add_argument('--os-notify', action='store_true', help='OS通知を利用（失敗時はターミナル出力）')

    subparsers.add_parser('list', help='全通知メッセージ一覧')
    subparsers.add_parser('summary', help='Skill概要')
    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == 'alert' or args.command is None:
        count = getattr(args, 'number', 1)
        interval = getattr(args, 'interval', 0)
        notify = getattr(args, 'os_notify', False)
        alert(count=count, interval=interval, notify=notify)
    elif args.command == 'list':
        list_messages()
    elif args.command == 'summary':
        summary()
    else:
        print("コマンドが不明です。--help を参照してください。")
        sys.exit(1)

if __name__ == '__main__':
    main()
