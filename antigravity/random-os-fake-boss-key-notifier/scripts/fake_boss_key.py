import tkinter as tk
import random
import argparse
import sys
import time
from datetime import datetime

FAKE_TITLES = [
    "AI経営会議ダッシュボード",
    "次世代AI業務進捗レポート",
    "経営層向けリアルタイム指標",
    "AI自動KPI監視システム",
    "全社業績速報 (自動生成)",
    "秘密プロジェクト進捗グラフ",
    "経営分析AIレポート",
    "社内AI連携状況ダッシュボード",
    "重要業務アラート通知",
    "AI業務最適化レポート"
]

FAKE_BODIES = [
    "重要な業務指標をリアルタイムで集計中... (最終更新: {now})",
    "部門別KPI進捗率: {percent}% (自動生成)",
    "AIが自動解析した最新業務状況を表示中...",
    "経営層向けダッシュボード: {now}",
    "AI業務最適化アルゴリズム稼働中...",
    "全社業績速報: {percent}% 達成 (試算)",
    "AI自動レポート生成完了。詳細は管理画面へ。",
    "機密プロジェクト進捗: {percent}% (自動抽出)",
    "AI分析による業務効率化レポート準備中...",
    "経営会議用資料: {now}"
]

LOG_FILE = "fake_boss_key.log"


def random_notification():
    now = datetime.now().strftime('%Y-%m-%d %H:%M')
    percent = random.randint(70, 99)
    title = random.choice(FAKE_TITLES)
    body_template = random.choice(FAKE_BODIES)
    body = body_template.format(now=now, percent=percent)
    return title, body


def show_notification(title, body):
    root = tk.Tk()
    root.title("Fake OS Notification")
    root.attributes('-topmost', True)
    root.geometry('420x140+200+200')
    root.resizable(False, False)
    frame = tk.Frame(root, bg="#f2f2f2", bd=2, relief=tk.RIDGE)
    frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    lbl_title = tk.Label(frame, text=title, font=("Meiryo", 14, "bold"), bg="#f2f2f2", fg="#1a237e")
    lbl_title.pack(anchor='w', pady=(0, 8))

    lbl_body = tk.Label(frame, text=body, font=("Meiryo", 11), bg="#f2f2f2", fg="#263238", wraplength=380, justify='left')
    lbl_body.pack(anchor='w', pady=(0, 8))

    btn_close = tk.Button(frame, text="閉じる", command=root.destroy)
    btn_close.pack(anchor='e', pady=(8, 0))

    # ログ出力
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"[{datetime.now().isoformat()}] {title} | {body}\n")

    root.mainloop()


def list_log():
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            if not lines:
                print("ログはありません。")
                return
            print("--- フェイク通知履歴 ---")
            for line in lines[-10:]:
                print(line.strip())
    except FileNotFoundError:
        print("ログファイルが存在しません。通知を一度も表示していません。")


def summary_log():
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            print(f"通知履歴件数: {len(lines)}")
            if lines:
                print(f"最新通知: {lines[-1].strip()}")
    except FileNotFoundError:
        print("ログファイルが存在しません。")


def parse_args():
    parser = argparse.ArgumentParser(description='Fake Boss Key Notifier (OS風フェイク通知表示)')
    subparsers = parser.add_subparsers(dest='command')

    parser_notify = subparsers.add_parser('notify', help='フェイク通知を即表示')
    parser_list = subparsers.add_parser('list', help='通知履歴を表示')
    parser_summary = subparsers.add_parser('summary', help='通知履歴のサマリー')

    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == 'notify' or args.command is None:
        title, body = random_notification()
        show_notification(title, body)
    elif args.command == 'list':
        list_log()
    elif args.command == 'summary':
        summary_log()
    else:
        print("不明なコマンドです。--help を参照してください。")

if __name__ == '__main__':
    main()
