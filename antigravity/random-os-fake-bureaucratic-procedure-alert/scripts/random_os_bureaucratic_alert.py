import random
import sys
import argparse
import time
import platform

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

BUREAUCRATIC_TEMPLATES = [
    '[OS公式通知] 新規申請書「第{number}号様式」の提出が本日中に必要です。',
    '[行政手続き警告] 謎の承認フローが自動発動しました。担当者の捺印を取得してください。',
    '[重要] 第{number}回仮想住民票更新手続きが未完了です。至急、電子印鑑を押印してください。',
    '[OS庁] 申請書類「{doc_name}」の再提出が求められています。',
    '[手続き案内] システム内閣府より新たな許可証発行依頼が届きました。',
    '[通達] 仮想印鑑登録証明書の有効期限が迫っています。更新手続きを行ってください。',
    '[通知] 第{number}号仮想住民登録の承認が完了しました。',
    '[警告] 未提出の「{doc_name}」があります。至急ご対応ください。',
    '[OS手続き] 新規ユーザー登録にあたり、身元保証人の電子署名が必要です。',
    '[行政局] 仮想資産管理届の申請が受付待ちです。',
    '[重要通知] システム監査部より第{number}号調査報告書の提出依頼。',
    '[OS庁] 「{doc_name}」の承認フローが未完了です。',
    '[手続き案内] 仮想納税証明書の電子提出期限が本日です。',
    '[通達] 新規プロセス登録には追加の許可証が必要です。',
    '[通知] 第{number}回仮想住民総会の出席確認をお願いします。',
    '[警告] システム内閣府より新たな承認依頼が届きました。',
    '[重要] 仮想住民票の発行手続きが保留中です。',
    '[OS庁] 申請書類「{doc_name}」の電子押印が未完了です。',
    '[手続き案内] 仮想資産管理届の再提出が必要です。',
    '[通達] 新規申請書「第{number}号様式」の押印をお願いします。',
]

DOC_NAMES = [
    '仮想資産管理届',
    '電子印鑑登録申請書',
    '住民票更新依頼書',
    'システム監査報告書',
    '仮想納税証明書',
    'ユーザー登録確認書',
    '承認依頼状',
    '仮想住民票',
    '電子署名届',
    'プロセス登録申請書',
]

def generate_alert():
    template = random.choice(BUREAUCRATIC_TEMPLATES)
    number = random.randint(1, 99)
    doc_name = random.choice(DOC_NAMES)
    msg = template.format(number=number, doc_name=doc_name)
    return msg

def show_notification(title, message):
    if PLYER_AVAILABLE:
        notification.notify(title=title, message=message, app_name='Random OS Bureaucratic Alert', timeout=7)
    else:
        # Fallback: print to terminal
        print(f'{title}: {message}')

def log_alert(message, logfile='bureaucratic_alerts.log'):
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
    with open(logfile, 'a', encoding='utf-8') as f:
        f.write(f'[{timestamp}] {message}\n')

def list_alerts(logfile='bureaucratic_alerts.log', count=10):
    try:
        with open(logfile, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines[-count:]:
                print(line.strip())
    except FileNotFoundError:
        print('No alert log found.')

def summary_alerts(logfile='bureaucratic_alerts.log'):
    try:
        with open(logfile, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        print(f'Total alerts: {len(lines)}')
        doc_counter = {}
        for line in lines:
            for name in DOC_NAMES:
                if name in line:
                    doc_counter[name] = doc_counter.get(name, 0) + 1
        if doc_counter:
            print('Most frequently referenced documents:')
            for doc, cnt in sorted(doc_counter.items(), key=lambda x: -x[1])[:3]:
                print(f'  {doc}: {cnt} times')
    except FileNotFoundError:
        print('No alert log found.')

def main():
    parser = argparse.ArgumentParser(description='Random OS Bureaucratic Procedure Alert Skill')
    subparsers = parser.add_subparsers(dest='command')

    parser_log = subparsers.add_parser('log', help='Generate and show a random bureaucratic alert')
    parser_log.add_argument('--no-notify', action='store_true', help='Do not show desktop notification, only log and print')

    parser_list = subparsers.add_parser('list', help='List recent alerts')
    parser_list.add_argument('--count', type=int, default=10, help='Number of alerts to show')

    parser_summary = subparsers.add_parser('summary', help='Show alert summary')

    args = parser.parse_args()

    if args.command == 'log' or args.command is None:
        msg = generate_alert()
        if not args.command or not hasattr(args, 'no_notify') or not args.no_notify:
            show_notification('お役所手続き通知', msg)
        print(msg)
        log_alert(msg)
    elif args.command == 'list':
        list_alerts(count=args.count)
    elif args.command == 'summary':
        summary_alerts()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
