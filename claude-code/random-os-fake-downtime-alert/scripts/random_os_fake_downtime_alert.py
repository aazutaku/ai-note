import argparse
import random
import sys
import time
import platform
import subprocess
from typing import List

# 通知メッセージパターン
ALERT_TEMPLATES = [
    "[OS ALERT] 緊急ダウンタイム発生: {reason} 全サービスが{minutes}分後に停止します。原因: {cause}。復旧見込み: {recovery}。",
    "[OS NOTICE] 本システムは{minutes}分後に定期メンテナンスのため自動停止します。{advice}",
    "[OS WARNING] 臨時アップデート適用中。{minutes}分以内に全端末で再起動が必要です。",
    "[OS ALERT] {network_issue} サービス断が発生する可能性があります。",
    "[OS NOTICE] システム管理者からの通知: {festival} 全員で祈りましょう。",
    "[OS ALERT] {random_error}。{minutes}分後に自動復旧予定です。",
    "[OS WARNING] {maintenance} {advice}"
]

REASONS = [
    "予期せぬシステム障害により、",
    "外部からのアクセス集中により、",
    "不明なエラーが検出されたため、",
    "内部監査の結果、",
    "システムリソース逼迫のため、"
]

CAUSES = [
    "不明",
    "メモリリーク",
    "ネットワーク障害",
    "管理者操作ミス",
    "宇宙線の影響"
]

RECOVERIES = [
    "未定",
    "30分後",
    "明日午前中",
    "次回アップデート時",
    "管理者の気分次第"
]

ADVICES = [
    "保存作業を推奨します。",
    "速やかにログアウトしてください。",
    "全作業を中断してください。",
    "コーヒーを飲んでお待ちください。",
    "深呼吸しましょう。"
]

NETWORK_ISSUES = [
    "ネットワーク層の異常を検知。",
    "DNS解決に失敗しています。",
    "パケット損失が多発しています。",
    "外部APIとの通信がタイムアウトしています。",
    "VPNトンネルが不安定です。"
]

FESTIVALS = [
    "本日はダウンタイム祭りです。",
    "システム停止記念日です。",
    "緊急メンテナンス週間です。",
    "無限ループ記念日です。",
    "全社一斉リフレッシュデーです。"
]

RANDOM_ERRORS = [
    "カーネルパニック発生",
    "メモリ不足エラー",
    "CPU温度異常",
    "ファイルシステム破損検出",
    "プロセスゾンビ化"
]

MAINTENANCES = [
    "突発メンテナンスを開始します。",
    "システムアップグレード作業を実施中。",
    "セキュリティパッチ適用中。",
    "バックアップ作業を実行しています。",
    "ログクリーニング中です。"
]

# ランダムな通知メッセージを生成
def generate_random_alert() -> str:
    template = random.choice(ALERT_TEMPLATES)
    minutes = random.choice([3, 5, 10, 30, 60])
    return template.format(
        reason=random.choice(REASONS),
        minutes=minutes,
        cause=random.choice(CAUSES),
        recovery=random.choice(RECOVERIES),
        advice=random.choice(ADVICES),
        network_issue=random.choice(NETWORK_ISSUES),
        festival=random.choice(FESTIVALS),
        random_error=random.choice(RANDOM_ERRORS),
        maintenance=random.choice(MAINTENANCES)
    )

# OSごとのネイティブ通知
def send_os_notification(title: str, message: str):
    system = platform.system()
    try:
        if system == "Darwin":  # macOS
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "{title}"'
            ])
        elif system == "Linux":
            subprocess.run([
                "notify-send", title, message
            ])
        elif system == "Windows":
            from win10toast import ToastNotifier
            toaster = ToastNotifier()
            toaster.show_toast(title, message, duration=5)
        else:
            print(f"[{title}] {message}")
    except Exception as e:
        print(f"通知送信に失敗しました: {e}")
        print(f"[{title}] {message}")

# CLIサブコマンド: log, list, summary
def log_alert():
    alert = generate_random_alert()
    print(alert)
    send_os_notification("OS Fake Downtime", alert)

# 履歴管理(メモリのみ)
ALERT_HISTORY: List[str] = []

def list_alerts():
    if not ALERT_HISTORY:
        print("通知履歴はありません。")
    else:
        for i, alert in enumerate(ALERT_HISTORY, 1):
            print(f"{i}: {alert}")

def summary_alerts():
    print(f"発行済み通知数: {len(ALERT_HISTORY)}")
    if ALERT_HISTORY:
        print(f"最新通知: {ALERT_HISTORY[-1]}")

# メイン関数
def main():
    parser = argparse.ArgumentParser(description="Random OS Fake Downtime Alert Skill")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("log", help="ランダムなダウンタイム通知を生成・表示")
    subparsers.add_parser("list", help="通知履歴を一覧表示")
    subparsers.add_parser("summary", help="通知履歴のサマリを表示")

    args = parser.parse_args()
    if args.command == "log" or args.command is None:
        alert = generate_random_alert()
        ALERT_HISTORY.append(alert)
        print(alert)
        send_os_notification("OS Fake Downtime", alert)
    elif args.command == "list":
        list_alerts()
    elif args.command == "summary":
        summary_alerts()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
