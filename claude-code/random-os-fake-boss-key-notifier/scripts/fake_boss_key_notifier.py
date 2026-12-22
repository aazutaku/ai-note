import sys
import random
import time
import argparse
import platform
from datetime import datetime

try:
    if platform.system() == 'Windows':
        from win10toast import ToastNotifier
    elif platform.system() == 'Darwin':
        import subprocess
    else:
        import notify2
except ImportError:
    pass

NOTIFICATION_TEMPLATES = [
    {
        'title': '経営会議ダッシュボード - {quarter}',
        'content': '最新AI業務進捗レポートを確認中...'
    },
    {
        'title': '情報セキュリティ監査ダッシュボード',
        'content': 'システム監査ログを集計しています。'
    },
    {
        'title': 'AIプロジェクト進捗モニター',
        'content': '各タスクの進捗率を自動集計中。'
    },
    {
        'title': '社内DX戦略会議ログ',
        'content': '重要議題の要約を生成しています。'
    },
    {
        'title': 'グローバル売上レポート',
        'content': '最新売上データを取得中...'
    },
    {
        'title': 'AI監査委員会レポート',
        'content': 'AI活用状況を監査中。'
    },
    {
        'title': '経営分析ダッシュボード',
        'content': '経営指標のKPIを再集計しています。'
    },
    {
        'title': '人事評価サマリーレポート',
        'content': '従業員評価データを集計中。'
    },
    {
        'title': '情報システム部・緊急対応ダッシュボード',
        'content': '障害発生状況をモニタリングしています。'
    },
    {
        'title': '社外監査対応レポート',
        'content': '監査質問への回答を準備中。'
    }
]

HISTORY = []


def get_random_notification():
    template = random.choice(NOTIFICATION_TEMPLATES)
    now = datetime.now()
    quarter = f"Q{(now.month-1)//3+1}"
    title = template['title'].format(quarter=quarter)
    content = template['content']
    timestamp = now.strftime('%Y-%m-%d %H:%M:%S')
    return {'title': title, 'content': content, 'timestamp': timestamp}


def show_notification(title, content):
    sys_os = platform.system()
    if sys_os == 'Windows':
        try:
            toaster = ToastNotifier()
            toaster.show_toast(title, content, duration=5, threaded=True)
        except Exception as e:
            print(f"[Fake OS Notifier] 通知失敗: {e}")
    elif sys_os == 'Darwin':
        try:
            script = f'display notification "{content}" with title "{title}"'
            subprocess.run(['osascript', '-e', script])
        except Exception as e:
            print(f"[Fake OS Notifier] 通知失敗: {e}")
    else:
        try:
            notify2.init('FakeBossKeyNotifier')
            n = notify2.Notification(title, content)
            n.set_timeout(5000)
            n.show()
        except Exception as e:
            print(f"[Fake OS Notifier] 通知失敗: {e}")


def log_notification(notification):
    HISTORY.append(notification)


def list_history():
    if not HISTORY:
        print("履歴はありません。")
        return
    for n in HISTORY:
        print(f"[Fake OS Notifier]\nタイトル: {n['title']}\n内容: {n['content']}\n時刻: {n['timestamp']}\n")


def main():
    parser = argparse.ArgumentParser(description='Fake Boss Key Notifier (OS風フェイク通知表示)')
    parser.add_argument('--show', action='store_true', help='即時にフェイク通知を表示')
    parser.add_argument('--list', action='store_true', help='通知履歴を表示')
    args = parser.parse_args()

    if args.show:
        notification = get_random_notification()
        show_notification(notification['title'], notification['content'])
        log_notification(notification)
        print(f"[Fake OS Notifier]\nタイトル: {notification['title']}\n内容: {notification['content']}\n時刻: {notification['timestamp']}")
    elif args.list:
        list_history()
    else:
        print("--show で通知表示、--list で履歴表示が可能です。")

if __name__ == '__main__':
    main()
