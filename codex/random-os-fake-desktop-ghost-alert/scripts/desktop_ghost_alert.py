import sys
import argparse
import random
import time
import platform
import subprocess

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

GHOST_MESSAGES = [
    "デスクトップ上で未登録のウィンドウが一瞬表示されました。心霊現象の可能性があります。",
    "あなたのカーソルが勝手に動き出しそうです。念のため注意してください。",
    "ファイル名が勝手に変わる気配を感じます。保存はお早めに。",
    "不審な影が画面右下に出現しました。詳細は不明です。",
    "予期しないプロセスが一瞬だけ起動しました。幽霊現象の疑いがあります。",
    "デスクトップの壁紙が一瞬だけ変わったように見えました。",
    "未確認のショートカットが自動生成されるかもしれません。",
    "タスクバーに見慣れないアイコンが出現した気配があります。",
    "画面の明るさが一瞬だけ変化したように感じます。",
    "マウスクリック音が重複して聞こえる現象を検知しました。"
]

def send_notification(title, message):
    if PLYER_AVAILABLE:
        try:
            notification.notify(
                title=title,
                message=message,
                app_name="OS Ghost Alert",
                timeout=5
            )
            return True
        except Exception as e:
            print(f"[通知失敗] {e}")
    # Fallback: Linux notify-send
    if platform.system() == "Linux":
        try:
            subprocess.run(['notify-send', title, message], check=True)
            return True
        except Exception:
            pass
    # Fallback: macOS osascript
    if platform.system() == "Darwin":
        try:
            script = f'display notification "{message}" with title "{title}"'
            subprocess.run(['osascript', '-e', script], check=True)
            return True
        except Exception:
            pass
    # Fallback: print to terminal
    print(f"[{title}] {message}")
    return False

def random_ghost_message():
    return random.choice(GHOST_MESSAGES)

def alert_command(args):
    message = random_ghost_message()
    send_notification("OS警告", message)

def list_command(args):
    print("--- 登録済み心霊警告メッセージ一覧 ---")
    for i, msg in enumerate(GHOST_MESSAGES, 1):
        print(f"{i:2d}: {msg}")

def summary_command(args):
    print("# random-os-fake-desktop-ghost-alert 概要")
    print("このスクリプトは、デスクトップやターミナルにランダムな心霊現象風の警告を表示します。ジョーク用途で、実際のファイルやシステムには影響しません。")
    print(f"登録済みメッセージ数: {len(GHOST_MESSAGES)}")
    print(f"通知API: {'plyer' if PLYER_AVAILABLE else 'notify-send/osascript/print'}")

def main():
    parser = argparse.ArgumentParser(description="random-os-fake-desktop-ghost-alert: デスクトップ心霊警告ジョーク通知ツール")
    subparsers = parser.add_subparsers(dest="command", required=True)

    parser_alert = subparsers.add_parser("alert", help="ランダムな心霊警告通知を1回表示")
    parser_alert.set_defaults(func=alert_command)

    parser_list = subparsers.add_parser("list", help="登録済みの心霊警告メッセージ一覧を表示")
    parser_list.set_defaults(func=list_command)

    parser_summary = subparsers.add_parser("summary", help="このSkillの概要を表示")
    parser_summary.set_defaults(func=summary_command)

    args = parser.parse_args()
    try:
        args.func(args)
    except Exception as e:
        print(f"[エラー] {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
