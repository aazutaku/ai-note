import os
import sys
import random
import platform
import subprocess
import argparse
from typing import List

CAT_SOUNDS = [
    "にゃーん",
    "シャー！",
    "ごろごろ……",
    "みゃっ",
    "フーッ",
    "ニャッ",
    "ミャオ！",
    "ぷるるっ",
    "ニャーン",
    "すりすり…",
    "カリカリ…",
    "パタパタ",
    "ぴゃー！",
    "むふー",
    "ゴロゴロゴロ…"
]

NOTIFY_COMMANDS = {
    'Darwin': lambda msg: ["osascript", "-e", f'display notification "{msg}" with title "OS公式猫"'],
    'Linux': lambda msg: ["notify-send", "OS公式猫", msg],
    'Windows': lambda msg: ["powershell", "-Command", f'[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; $template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02); $textNodes = $template.GetElementsByTagName(\"text\"); $textNodes.Item(0).AppendChild($template.CreateTextNode(\"OS公式猫\")) > $null; $textNodes.Item(1).AppendChild($template.CreateTextNode(\"{msg}\")) > $null; $toast = [Windows.UI.Notifications.ToastNotification]::new($template); $notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier(\"CatCommitNotifier\"); $notifier.Show($toast);']
}

def pick_random_cat_sound() -> str:
    return random.choice(CAT_SOUNDS)

def notify_cat_sound(sound: str) -> bool:
    system = platform.system()
    msg = f'「{sound}」'
    if system in NOTIFY_COMMANDS:
        try:
            cmd = NOTIFY_COMMANDS[system](msg)
            subprocess.run(cmd, check=True)
            return True
        except Exception as e:
            print(f"[警告] 通知失敗: {e}")
            return False
    else:
        print(f"[警告] 未対応OS({system})のため通知できません")
        return False

def print_terminal_cat_sound(sound: str):
    print(f'🐾 OS公式猫: 「{sound}」')

def log_event(sound: str, logfile: str = None):
    if logfile:
        try:
            with open(logfile, 'a', encoding='utf-8') as f:
                f.write(f'{sound}\n')
        except Exception as e:
            print(f"[警告] ログ出力失敗: {e}")

def list_cat_sounds():
    print("-- 利用可能な猫鳴き声 --")
    for s in CAT_SOUNDS:
        print(f'- {s}')

def summary(logfile: str = None):
    if logfile and os.path.exists(logfile):
        with open(logfile, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        print(f'== 鳴き声通知履歴 ({len(lines)}回) ==')
        for i, l in enumerate(lines[-10:]):
            print(f'{i+1}: {l.strip()}')
    else:
        print("ログファイルが見つかりません。")

def main():
    parser = argparse.ArgumentParser(description='Git commit時に猫鳴き声を通知するスキル')
    subparsers = parser.add_subparsers(dest='command')

    parser_notify = subparsers.add_parser('notify', help='ランダムな猫鳴き声を通知')
    parser_notify.add_argument('--log', type=str, help='鳴き声を記録するログファイルパス')
    parser_notify.add_argument('--no-terminal', action='store_true', help='ターミナル出力を省略')

    parser_list = subparsers.add_parser('list', help='利用可能な猫鳴き声一覧を表示')

    parser_summary = subparsers.add_parser('summary', help='鳴き声通知履歴を表示')
    parser_summary.add_argument('--log', type=str, help='ログファイルパス')

    args = parser.parse_args()

    if args.command == 'notify':
        sound = pick_random_cat_sound()
        notified = notify_cat_sound(sound)
        if not args.no_terminal or not notified:
            print_terminal_cat_sound(sound)
        log_event(sound, args.log)
    elif args.command == 'list':
        list_cat_sounds()
    elif args.command == 'summary':
        summary(args.log)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
