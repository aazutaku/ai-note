import sys
import argparse
import random
import platform
import subprocess
import time
from typing import List

# 通知メッセージのテンプレート集
TEMPLATES = [
    '[OS公式通知] 新たな捺印手続きが検出されました。至急、第{num}号様式に署名・押印してください。',
    '[お役所手続きアラート] 本日中に仮想住民票の再発行申請が必要です。',
    '[重要] 承認フロー第{step}段階が未完了です。担当官の割り当てをお忘れなく。',
    '[通知] システム管理局より：謎の書類「第{prefix}-{num}号」への対応が求められています。',
    '[警告] 新規プロトコル「超特急手続き」への参加申請が開始されました。',
    '[OS手続き通知] 仮想印鑑の登録更新期限が迫っています。',
    '[手続き進捗] 第{num}号様式の提出がシステムにより自動検出されました。',
    '[申請受付] 本日中に「{random_doc}」の提出が必要です。',
    '[承認フロー] 担当官による謎の承認待ちです。',
    '[行政連絡] 仮想住民基本台帳の更新申請が未完了です。',
    '[OS警告] 手続き番号「{prefix}{num}」が期限切れです。',
    '[通知] 新規様式「第{num}号」への記入漏れが検出されました。',
]

RANDOM_DOCS = [
    '電子印鑑登録届',
    '仮想住民票',
    '第47号様式',
    '超特急手続き申請書',
    '謎の承認依頼書',
    '第X-999号書類',
    '仮想行政手続き報告書',
]

PREFIXES = ['A', 'B', 'X', 'Z', 'Q', 'K', 'Y']

# 通知の表示

def show_notification(message: str):
    system = platform.system()
    try:
        if system == 'Darwin':
            # macOS: osascript
            subprocess.run(['osascript', '-e', f'display notification "{message}" with title "Bureaucratic Procedure"'], check=True)
        elif system == 'Linux':
            # Linux: notify-send
            subprocess.run(['notify-send', 'Bureaucratic Procedure', message], check=True)
        elif system == 'Windows':
            # Windows: powershell toast
            ps_script = f'[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null;'
            ps_script += f'$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02);'
            ps_script += f'$textNodes = $template.GetElementsByTagName("text");'
            ps_script += f'$textNodes.Item(0).AppendChild($template.CreateTextNode("Bureaucratic Procedure")) > $null;'
            ps_script += f'$textNodes.Item(1).AppendChild($template.CreateTextNode("{message}")) > $null;'
            ps_script += f'$toast = [Windows.UI.Notifications.ToastNotification]::new($template);'
            ps_script += f'$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("random-os-fake-bureaucratic-procedure-alert");'
            ps_script += f'$notifier.Show($toast);'
            subprocess.run(['powershell', '-Command', ps_script], check=True)
        else:
            # その他: 標準出力
            print(f'[Bureaucratic Procedure] {message}')
    except Exception as e:
        print(f'通知エラー: {e}\n内容: {message}')

# メッセージ生成

def generate_message() -> str:
    template = random.choice(TEMPLATES)
    num = random.randint(10, 999)
    step = random.randint(1, 5)
    prefix = random.choice(PREFIXES)
    random_doc = random.choice(RANDOM_DOCS)
    return template.format(num=num, step=step, prefix=prefix, random_doc=random_doc)

# ログ機能
LOG_FILE = 'bureaucratic_procedure_alert.log'

def log_message(msg: str):
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f'{timestamp}\t{msg}\n')

def list_logs(limit=20):
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines[-limit:]:
                print(line.strip())
    except FileNotFoundError:
        print('ログファイルが存在しません。')

def summary_logs():
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            print(f'通知履歴: {len(lines)} 件')
    except FileNotFoundError:
        print('ログファイルが存在しません。')

# CLIパーサ

def main():
    parser = argparse.ArgumentParser(description='random-os-fake-bureaucratic-procedure-alert: 架空お役所通知スクリプト')
    subparsers = parser.add_subparsers(dest='command')

    # 通知発動
    parser_alert = subparsers.add_parser('alert', help='ランダムなお役所通知を発動')
    parser_alert.add_argument('--count', type=int, default=1, help='通知回数')
    parser_alert.add_argument('--interval', type=float, default=0.0, help='通知間隔(秒)')

    # ログ閲覧
    parser_list = subparsers.add_parser('list', help='通知ログを表示')
    parser_list.add_argument('--limit', type=int, default=20, help='表示件数')

    # ログ件数サマリ
    parser_summary = subparsers.add_parser('summary', help='通知履歴の件数を表示')

    args = parser.parse_args()

    if args.command == 'alert':
        for i in range(args.count):
            msg = generate_message()
            show_notification(msg)
            log_message(msg)
            if args.interval > 0 and i < args.count - 1:
                time.sleep(args.interval)
    elif args.command == 'list':
        list_logs(limit=args.limit)
    elif args.command == 'summary':
        summary_logs()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
