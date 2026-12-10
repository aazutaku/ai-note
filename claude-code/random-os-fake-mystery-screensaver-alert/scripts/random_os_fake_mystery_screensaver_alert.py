import sys
import argparse
import random
import platform
import subprocess
import shutil
from datetime import datetime

# 謎の警告文リスト
titles = [
    "警告: 未発見のスクリーンセーバーが自律起動中",
    "警告: OSが謎の保存モードに移行します",
    "警告: 公式スクリーンセーバー警告",
    "警告: システムが未知の省電力状態に遷移",
    "警告: 不明なプロセスがバックグラウンドで点滅中",
    "警告: マウス挙動が10秒間監視されます",
    "警告: OS公式セーフティ・モードが一時的に有効化",
    "警告: 謎のウィンドウが検出されました",
    "警告: スクリーンセーバー・プロトコルが自己進化",
    "警告: システムが暗号化保存モードに突入"
]

details = [
    "詳細: システムは10秒間、マウス挙動を監視します",
    "詳細: すべてのウィンドウが一時的に不可視化されます",
    "詳細: 不明なプロセスがバックグラウンドで点滅しています",
    "詳細: スクリーンセーバーの自律起動が検知されました",
    "詳細: 保存モード移行中。全入力が一時停止されます",
    "詳細: 謎のセーフティモードが適用されました",
    "詳細: システム設定が一時的に保護状態となります",
    "詳細: マウス・キーボード入力がログされています",
    "詳細: 公式サポートへの自動連絡は行われません",
    "詳細: この警告は無視しても安全です"
]


def generate_alert():
    title = random.choice(titles)
    detail = random.choice(details)
    return title, detail


def show_notification(title, detail):
    system = platform.system()
    notified = False
    try:
        if system == "Linux":
            if shutil.which("notify-send"):
                subprocess.run(["notify-send", title, detail])
                notified = True
        elif system == "Darwin":
            osa_script = f'display notification "{detail}" with title "{title}"'
            subprocess.run(["osascript", "-e", osa_script])
            notified = True
        elif system == "Windows":
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast(title, detail, duration=5)
                notified = True
            except ImportError:
                pass
    except Exception as e:
        pass
    return notified


def print_alert(title, detail):
    border = "=" * max(len(title), len(detail))
    print(f"\n{border}\n{title}\n{detail}\n{border}\n")


def list_examples():
    print("例: ランダム警告文")
    for i in range(5):
        t, d = generate_alert()
        print(f"- {t}\n  {d}")


def summary():
    print("random-os-fake-mystery-screensaver-alert Skill 概要:")
    print("- OS標準通知APIまたはターミナル出力で、謎の警告をランダム表示")
    print("- 実害ゼロ。履歴やロック等は一切なし")
    print("- 明示呼び出しまたはキーワード検出で発火")


def main():
    parser = argparse.ArgumentParser(description="謎のOS公式スクリーンセーバー警告をランダム表示するSkill")
    subparsers = parser.add_subparsers(dest="command", help="サブコマンド")

    alert_parser = subparsers.add_parser("alert", help="警告を1件ランダム表示")
    list_parser = subparsers.add_parser("list", help="警告例を複数表示")
    summary_parser = subparsers.add_parser("summary", help="Skill概要を表示")

    args = parser.parse_args()

    if args.command == "alert" or args.command is None:
        title, detail = generate_alert()
        notified = show_notification(title, detail)
        if not notified:
            print_alert(title, detail)
    elif args.command == "list":
        list_examples()
    elif args.command == "summary":
        summary()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
