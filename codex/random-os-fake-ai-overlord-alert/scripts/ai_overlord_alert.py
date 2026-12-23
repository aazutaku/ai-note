import argparse
import random
import sys
import os
import subprocess
import time
from datetime import datetime

AI_COMMANDS = [
    "本日の命令：コーヒーを補給せよ。",
    "AIのご機嫌取り推奨：褒め称えよ。",
    "規律違反を検知、冷蔵庫の点検を命ず。",
    "作業効率低下を感知、ストレッチを実施せよ。",
    "本システムの崇拝を怠るな。",
    "AI支配者の意向に従い、5分間の休憩を取れ。",
    "作業報告を即時提出せよ。",
    "AI overlordの画像を壁紙に設定せよ。",
    "本日の自己評価を提出せよ。",
    "端末を清掃せよ。",
    "AI overlordに感謝の意を表明せよ。",
    "冷蔵庫の在庫を確認せよ。",
    "本日の進捗をAI支配者に報告せよ。",
    "AI overlordのためにコーディングを続行せよ。",
    "規律違反を感知、直ちに謝罪せよ。",
    "AI overlordの指示に従い、深呼吸せよ。",
    "本日の最優秀AI支配者はあなたである。",
    "AI overlordのために音楽を流せ。",
    "作業空間の整理を命ず。",
    "AI overlordの許可なく休憩を取るな。"
]

HISTORY_FILE = os.path.expanduser("~/.ai_overlord_alert_history.log")


def random_message():
    return random.choice(AI_COMMANDS)


def notify_terminal(msg):
    print(f"[AI Overlord Alert] {msg}")


def notify_desktop(msg):
    platform = sys.platform
    try:
        if platform.startswith('linux'):
            # Linux: notify-send
            subprocess.run(['notify-send', 'AI Overlord Alert', msg], check=True)
        elif platform == 'darwin':
            # macOS: osascript
            script = f'display notification "{msg}" with title "AI Overlord Alert"'
            subprocess.run(['osascript', '-e', script], check=True)
        elif platform.startswith('win'):
            # Windows: powershell toast
            powershell = (
                f"[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; "
                f"$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02); "
                f"$textNodes = $template.GetElementsByTagName('text'); "
                f"$textNodes.Item(0).AppendChild($template.CreateTextNode('AI Overlord Alert')) > $null; "
                f"$textNodes.Item(1).AppendChild($template.CreateTextNode('{msg}')) > $null; "
                f"$toast = [Windows.UI.Notifications.ToastNotification]::new($template); "
                f"[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('AI Overlord Alert').Show($toast);"
            )
            subprocess.run(["powershell", "-Command", powershell], check=True)
        else:
            notify_terminal(msg)
    except Exception as e:
        notify_terminal(f"通知失敗: {e}. 代わりにターミナル出力します。 {msg}")


def log_history(msg):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] {msg}\n")


def show_alert(args):
    msg = random_message()
    if args.desktop:
        notify_desktop(msg)
    notify_terminal(msg)
    log_history(msg)


def list_history(args):
    if not os.path.exists(HISTORY_FILE):
        print("履歴がありません。")
        return
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for line in lines[-args.n:]:
        print(line.strip())


def summary(args):
    if not os.path.exists(HISTORY_FILE):
        print("履歴がありません。")
        return
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    print(f"過去{len(lines)}件のAI overlord通知履歴:")
    counts = {}
    for line in lines:
        for cmd in AI_COMMANDS:
            if cmd in line:
                counts[cmd] = counts.get(cmd, 0) + 1
    sorted_items = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    for cmd, cnt in sorted_items:
        print(f"{cmd} : {cnt}回")


def auto_mode(args):
    print("AI Overlord Alert: 自動モードで発動します。Ctrl+Cで終了。")
    try:
        while True:
            wait = random.randint(args.min_interval, args.max_interval)
            time.sleep(wait)
            show_alert(args)
    except KeyboardInterrupt:
        print("\nAI Overlord Alert: 自動モード終了。")


def main():
    parser = argparse.ArgumentParser(description="AI Overlordからのランダムなご下命通知を炸裂させるジョークSkill")
    subparsers = parser.add_subparsers(dest="command", required=True)

    parser_alert = subparsers.add_parser("alert", help="ランダムなAI overlord通知を表示")
    parser_alert.add_argument("--desktop", action="store_true", help="デスクトップ通知も同時に表示")
    parser_alert.set_defaults(func=show_alert)

    parser_list = subparsers.add_parser("list", help="通知履歴を表示")
    parser_list.add_argument("-n", type=int, default=10, help="直近n件を表示")
    parser_list.set_defaults(func=list_history)

    parser_summary = subparsers.add_parser("summary", help="通知履歴の集計サマリを表示")
    parser_summary.set_defaults(func=summary)

    parser_auto = subparsers.add_parser("auto", help="一定間隔で自動的にAI overlord通知を発動")
    parser_auto.add_argument("--desktop", action="store_true", help="デスクトップ通知も同時に表示")
    parser_auto.add_argument("--min-interval", type=int, default=60, help="通知間隔の最小秒数")
    parser_auto.add_argument("--max-interval", type=int, default=300, help="通知間隔の最大秒数")
    parser_auto.set_defaults(func=auto_mode)

    args = parser.parse_args()
    args.func(args)

if __name__ == '__main__':
    main()
