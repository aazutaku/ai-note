import argparse
import os
import platform
import random
import subprocess
import sys
from typing import List

CAT_SOUNDS = [
    "にゃーん",
    "シャー！",
    "ごろごろ……",
    "みゃあ",
    "ふみふみ",
    "ニャッ",
    "ミャー",
    "ニャゴ",
    "フーッ",
    "ぷるる",
    "にゃおーん",
    "クルル",
    "ぷすー",
    "ゴロゴロゴロ",
    "スリスリ",
    "チラッ",
    "プイッ",
    "ピョン",
    "トコトコ",
    "パタパタ",
    "カリカリ"
]

NOTIFY_TITLE = "Cat Commit Notifier"


def random_cat_sound() -> str:
    return random.choice(CAT_SOUNDS)


def notify_terminal(sound: str):
    print(f"[{NOTIFY_TITLE}] 猫が鳴きました: 「{sound}」")


def notify_desktop(sound: str):
    system = platform.system()
    message = f"猫が鳴きました: 『{sound}』"
    try:
        if system == "Darwin":
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "{NOTIFY_TITLE}"'
            ], check=True)
        elif system == "Linux":
            subprocess.run([
                "notify-send", NOTIFY_TITLE, message], check=True)
        elif system == "Windows":
            # Windows 10+ PowerShell通知
            script = f'[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null;'
            script += f'$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02);'
            script += f'$template.GetElementsByTagName("text")[0].AppendChild($template.CreateTextNode("{NOTIFY_TITLE}")) > $null;'
            script += f'$template.GetElementsByTagName("text")[1].AppendChild($template.CreateTextNode("{message}")) > $null;'
            script += f'$toast = [Windows.UI.Notifications.ToastNotification]::new($template);'
            script += f'$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("CatCommitNotifier");'
            script += f'$notifier.Show($toast);'
            subprocess.run([
                "powershell", "-Command", script
            ], check=True)
        else:
            notify_terminal(sound)
    except Exception as e:
        notify_terminal(sound)


def list_sounds():
    print("登録されている猫鳴き声一覧:")
    for i, sound in enumerate(CAT_SOUNDS, 1):
        print(f"{i}. {sound}")


def add_sound(new_sound: str):
    if new_sound not in CAT_SOUNDS:
        CAT_SOUNDS.append(new_sound)
        print(f"追加しました: {new_sound}")
    else:
        print("既に登録済みです。")


def summary():
    print(f"登録鳴き声数: {len(CAT_SOUNDS)}")
    print(f"例: {', '.join(random.sample(CAT_SOUNDS, min(5, len(CAT_SOUNDS))))}")


def main():
    parser = argparse.ArgumentParser(description="Git commit時に猫の鳴き声を通知するスクリプト")
    subparsers = parser.add_subparsers(dest="command")

    parser_notify = subparsers.add_parser("notify", help="鳴き声をランダム通知")
    parser_notify.add_argument("--desktop", action="store_true", help="デスクトップ通知を強制する")

    parser_list = subparsers.add_parser("list", help="鳴き声一覧を表示")
    parser_add = subparsers.add_parser("add", help="鳴き声を追加")
    parser_add.add_argument("sound", type=str, help="追加する鳴き声")
    parser_summary = subparsers.add_parser("summary", help="鳴き声要約を表示")

    args = parser.parse_args()

    if args.command == "notify":
        sound = random_cat_sound()
        if args.desktop:
            notify_desktop(sound)
        else:
            # 環境変数でデスクトップ通知を抑制可能
            if os.environ.get("CAT_COMMIT_NOTIFIER_TERMINAL_ONLY", "0") == "1":
                notify_terminal(sound)
            else:
                notify_desktop(sound)
    elif args.command == "list":
        list_sounds()
    elif args.command == "add":
        add_sound(args.sound)
    elif args.command == "summary":
        summary()
    else:
        # デフォルト動作: 通知
        sound = random_cat_sound()
        if os.environ.get("CAT_COMMIT_NOTIFIER_TERMINAL_ONLY", "0") == "1":
            notify_terminal(sound)
        else:
            notify_desktop(sound)

if __name__ == '__main__':
    main()
