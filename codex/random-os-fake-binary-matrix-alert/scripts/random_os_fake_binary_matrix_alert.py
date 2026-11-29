import argparse
import random
import sys
import os
import time
from typing import List

# 警告メッセージ候補
ALERT_MESSAGES = [
    "マトリックス化進行中…各ビットの覚醒に備えよ",
    "バイナリの雨が降り始めました",
    "警告: OS領域に未知のバイナリ信号を検出",
    "システム・マトリックス警告: 01の奔流が観測されました",
    "あなたの作業空間にバイナリ・マトリックスが浸食中",
    "警告: ビット列の覚醒が始まっています",
    "バイナリ・マトリックス警告: 変換率上昇中",
    "OS公式: 01ストーム発生。各自待機せよ",
    "警告: マトリックス・シーケンス同期失敗",
    "バイナリの雨が降り注ぐ…"
]

# マトリックス風アスキーアート生成
def generate_matrix_art(rows: int = 8, cols: int = 20) -> str:
    art_lines = []
    for _ in range(rows):
        line = ''.join(random.choice(['0', '1']) for _ in range(cols))
        art_lines.append(line)
    return '\n'.join(art_lines)

# ランダムな警告メッセージを生成
def generate_alert_message() -> str:
    msg = random.choice(ALERT_MESSAGES)
    return f"警告: {msg}"

# 終了メッセージ候補
ENDING_MESSAGES = [
    "(バイナリの雨が止みました)",
    "(マトリックス化は一時停止しました)",
    "(警告: 状態は安定しています)",
    "(ビット列は沈静化しました)",
    "(システムは通常モードに復帰)",
    "(バイナリ・マトリックス警告終了)"
]

def generate_ending_message() -> str:
    return random.choice(ENDING_MESSAGES)

# ターミナル通知 (クロスプラットフォーム)
def notify_terminal(message: str, art: str, ending: str, color: bool = True):
    if color:
        # 緑色でマトリックス感を演出
        GREEN = '\033[92m'
        RESET = '\033[0m'
        print(f"{GREEN}{message}\n\n{art}\n\n{ending}{RESET}")
    else:
        print(f"{message}\n\n{art}\n\n{ending}")

# OS通知 (macOS/Linux/Windows)
def notify_os(message: str):
    try:
        if sys.platform == 'darwin':
            os.system(f"osascript -e 'display notification \"{message}\" with title \"Matrix Alert\"'")
        elif sys.platform.startswith('linux'):
            os.system(f"notify-send 'Matrix Alert' '{message}'")
        elif sys.platform.startswith('win'):
            # Windows 10+ 用 (PowerShell)
            escaped = message.replace("'", "''")
            cmd = (
                f"powershell -Command "
                f"[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; "
                f"$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02); "
                f"$template.GetElementsByTagName('text')[0].AppendChild($template.CreateTextNode('Matrix Alert')) > $null; "
                f"$template.GetElementsByTagName('text')[1].AppendChild($template.CreateTextNode('{escaped}')) > $null; "
                f"$toast = [Windows.UI.Notifications.ToastNotification]::new($template); "
                f"[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('Python').Show($toast);"
            )
            os.system(cmd)
        else:
            print("[通知未対応OS]")
    except Exception as e:
        print(f"[通知エラー]: {e}")

# CLIサブコマンド: alert (メイン), list, summary
def list_alerts():
    print("-- 警告メッセージ候補一覧 --")
    for i, msg in enumerate(ALERT_MESSAGES, 1):
        print(f"{i}. {msg}")

def summary():
    print("random-os-fake-binary-matrix-alert: サイバーなバイナリ警告をランダム演出します。\n")
    print("主な機能:")
    print("- ターミナル/OS通知にマトリックス風バイナリアートと警告文を表示")
    print("- 毎回内容がランダム")
    print("- 明示/暗黙トリガー両対応")
    print("- 無害な演出のみ")

# メイン処理
def main():
    parser = argparse.ArgumentParser(description='random-os-fake-binary-matrix-alert: サイバーなバイナリ警告を炸裂させるネタSkill')
    subparsers = parser.add_subparsers(dest='command')
    
    # alert サブコマンド
    parser_alert = subparsers.add_parser('alert', help='マトリックス警告を即時発動')
    parser_alert.add_argument('--os-notify', action='store_true', help='OS標準通知も同時に発火')
    parser_alert.add_argument('--rows', type=int, default=8, help='アスキーアートの行数')
    parser_alert.add_argument('--cols', type=int, default=20, help='アスキーアートの列数')
    parser_alert.add_argument('--no-color', action='store_true', help='色付けなし')

    # list サブコマンド
    parser_list = subparsers.add_parser('list', help='警告メッセージ候補を一覧表示')

    # summary サブコマンド
    parser_summary = subparsers.add_parser('summary', help='Skill概要を表示')

    args = parser.parse_args()
    if args.command == 'alert':
        message = generate_alert_message()
        art = generate_matrix_art(args.rows, args.cols)
        ending = generate_ending_message()
        notify_terminal(message, art, ending, not args.no_color)
        if args.os_notify:
            notify_os(f"{message} {ending}")
    elif args.command == 'list':
        list_alerts()
    elif args.command == 'summary':
        summary()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
