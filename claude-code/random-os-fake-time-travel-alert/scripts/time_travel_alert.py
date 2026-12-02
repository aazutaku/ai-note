import sys
import os
import random
import argparse
import platform
import subprocess
import time

# 各OSごとの通知関数
def notify_linux(message, title="OS ALERT"):
    try:
        import notify2
        notify2.init("Time Travel Alert")
        n = notify2.Notification(title, message)
        n.show()
    except ImportError:
        subprocess.run(["notify-send", title, message])
    except Exception as e:
        print(f"[通知失敗] {e}")

def notify_mac(message, title="OS ALERT"):
    script = f'display notification "{message}" with title "{title}"'
    try:
        subprocess.run(["osascript", "-e", script], check=True)
    except Exception as e:
        print(f"[通知失敗] {e}")

def notify_windows(message, title="OS ALERT"):
    try:
        from win10toast import ToastNotifier
        toaster = ToastNotifier()
        toaster.show_toast(title, message, duration=5)
    except ImportError:
        print(f"[{title}] {message}")
    except Exception as e:
        print(f"[通知失敗] {e}")

def notify_terminal(message, title="OS ALERT"):
    print(f"[{title}] {message}")

def send_notification(message, title="OS ALERT"):
    system = platform.system()
    if system == "Linux":
        notify_linux(message, title)
    elif system == "Darwin":
        notify_mac(message, title)
    elif system == "Windows":
        notify_windows(message, title)
    else:
        notify_terminal(message, title)

# タイムトラベル風ジョーク通知リスト
time_travel_alerts = [
    "タイムライン異常検知: システムが1985年に転送されました。",
    "未来からの干渉を検出。現在の操作は記録されます。",
    "ファイル名が昭和風に自動変換されます。",
    "時空間シフト: あなたの作業ディレクトリは1970年代仕様に切り替わりました。",
    "過去の自己からのメッセージ受信。",
    "警告: タイムパラドックス発生の可能性あり。",
    "OS公式: 未来のバージョンからの逆流を検知。",
    "あなたのコマンドが1980年代の仕様で解釈されます。",
    "システムクロックが西暦3000年にジャンプしました。",
    "昭和時代のネットワークプロトコルで通信中。",
    "時空警察より: 不正な時代移動を検出。",
    "未来の自分からの警告: この作業は危険です。",
    "ファイルシステムが8ビットモードに切り替わりました。",
    "時空間バッファオーバーフロー発生。",
    "OSカーネルが1964年版にダウングレードされました。"
]

# ログ管理用（Skill仕様上、実ファイル保存は行わないが、メモリ上で保持）
alert_log = []

# サブコマンド: log, list, summary
def log_alert(alert=None):
    if alert is None:
        alert = random.choice(time_travel_alerts)
    alert_log.append(alert)
    send_notification(alert)
    notify_terminal(alert)
    return alert

def list_alerts():
    if not alert_log:
        print("[INFO] まだアラートは発生していません。")
    else:
        print("[アラート履歴]")
        for i, alert in enumerate(alert_log, 1):
            print(f"{i}. {alert}")

def summary_alerts():
    print(f"[SUMMARY] 合計{len(alert_log)}件のタイムトラベル警告が発生しました。")
    if alert_log:
        print(f"最新: {alert_log[-1]}")

# 引数パース
def parse_args():
    parser = argparse.ArgumentParser(description="ランダムなタイムトラベル警告を表示するジョークSkill")
    subparsers = parser.add_subparsers(dest="command")

    parser_log = subparsers.add_parser("log", help="新しいタイムトラベル警告を表示")
    parser_log.add_argument("--alert", type=str, help="任意のカスタム警告文を指定")

    subparsers.add_parser("list", help="発生した警告履歴を一覧表示")
    subparsers.add_parser("summary", help="警告履歴のサマリを表示")
    return parser.parse_args()

def main():
    args = parse_args()
    if args.command == "log":
        if args.alert:
            log_alert(args.alert)
        else:
            log_alert()
    elif args.command == "list":
        list_alerts()
    elif args.command == "summary":
        summary_alerts()
    else:
        # デフォルト: logコマンド相当
        log_alert()

if __name__ == "__main__":
    main()
