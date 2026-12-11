import sys
import random
import argparse
import platform
import subprocess
import threading
import time

try:
    from plyer import notification
except ImportError:
    notification = None

LEGENDARY_MESSAGES = [
    'クリップボードに“古代の呪文”が記録されました。',
    '本日あなたは“Ctrl+Cマスター”に認定されました。',
    'クリップボードが“神託の書”に昇格しました。',
    '伝説のコピペが発動。次の貼り付けに祝福を。',
    '未知の古代文字列がクリップボードに発見されました。',
    'クリップボードが“伝説の巻物”となりました。',
    'あなたのコピー操作が神話級イベントに認定されました。',
    'OS公式通知：伝説のクリップボードが覚醒しました。',
    '本日は“伝説の貼り付け勇者”の称号が授与されます。',
    'クリップボードに“封印された秘宝”が追加されました。',
    '神秘的な力がクリップボードに宿りました。',
    'あなたのコピペが時空を超えました。',
    '伝説のOS通知：未知の力がクリップボードを満たしました。',
    '神話級アラート：クリップボードが祝福されました。',
    'クリップボードが“賢者の石”に変化しました。'
]

NOTIFY_TITLE_CANDIDATES = [
    '伝説のOS通知',
    '神話級アラート',
    '公式通知',
    'OS伝説',
    '神秘通知'
]

TRIGGER_KEYWORDS = [
    'コピー', 'クリップボード', '伝説', '神話', 'copy', 'clipboard', 'legend', 'myth'
]

class LegendaryClipboardAlert:
    def __init__(self, dry_run=False):
        self.dry_run = dry_run
        self.last_message = None

    def random_message(self):
        msg = random.choice(LEGENDARY_MESSAGES)
        title = random.choice(NOTIFY_TITLE_CANDIDATES)
        return f'[{title}] {msg}'

    def fire_notification(self, message=None):
        msg = message or self.random_message()
        self.last_message = msg
        if self.dry_run:
            print(msg)
            return
        # Try desktop notification
        if notification:
            try:
                notification.notify(title="", message=msg, app_name="LegendaryClipboardAlert", timeout=6)
                return
            except Exception:
                pass
        # Fallback to OS-specific notification
        os_name = platform.system()
        if os_name == 'Darwin':
            try:
                subprocess.run([
                    'osascript', '-e', f'display notification "{msg}" with title "LegendaryClipboardAlert"'
                ], check=True)
                return
            except Exception:
                pass
        elif os_name == 'Linux':
            try:
                subprocess.run([
                    'notify-send', 'LegendaryClipboardAlert', msg], check=True)
                return
            except Exception:
                pass
        elif os_name == 'Windows':
            try:
                import ctypes
                ctypes.windll.user32.MessageBoxW(0, msg, "LegendaryClipboardAlert", 0x40)
                return
            except Exception:
                pass
        # Terminal fallback
        print(msg)

    def monitor_clipboard(self, interval=3):
        try:
            import pyperclip
        except ImportError:
            sys.stderr.write("pyperclipが必要です。pip install pyperclip\n")
            return
        last_content = None
        try:
            while True:
                content = pyperclip.paste()
                if content != last_content and content.strip():
                    self.fire_notification()
                    last_content = content
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\nクリップボード監視を終了しました。")

    def trigger_on_text(self, text):
        for kw in TRIGGER_KEYWORDS:
            if kw.lower() in text.lower():
                self.fire_notification()
                return True
        return False

    def log(self):
        if self.last_message:
            print(self.last_message)
        else:
            print("まだ通知は発火していません。")

    def summary(self):
        print("このSkillは、コピペやクリップボード操作時に伝説級の通知をOSまたはターミナルに表示します。")


def main():
    parser = argparse.ArgumentParser(description="伝説のクリップボード通知スキル")
    subparsers = parser.add_subparsers(dest='command')

    parser_fire = subparsers.add_parser('fire', help='ランダムな伝説通知を即時発火')
    parser_fire.add_argument('--dry-run', action='store_true', help='通知をターミナルにのみ出力')

    parser_monitor = subparsers.add_parser('monitor', help='クリップボードを監視し、変更時に伝説通知')
    parser_monitor.add_argument('--interval', type=int, default=3, help='監視間隔(秒)')
    parser_monitor.add_argument('--dry-run', action='store_true', help='通知をターミナルにのみ出力')

    parser_trigger = subparsers.add_parser('trigger', help='テキストにキーワードが含まれる場合に通知')
    parser_trigger.add_argument('text', type=str, help='判定するテキスト')
    parser_trigger.add_argument('--dry-run', action='store_true')

    parser_log = subparsers.add_parser('log', help='直近の通知内容を表示')
    parser_summary = subparsers.add_parser('summary', help='Skillの概要を表示')

    args = parser.parse_args()
    alert = LegendaryClipboardAlert(dry_run=getattr(args, 'dry_run', False))

    if args.command == 'fire':
        alert.fire_notification()
    elif args.command == 'monitor':
        alert.monitor_clipboard(interval=args.interval)
    elif args.command == 'trigger':
        alert.trigger_on_text(args.text)
    elif args.command == 'log':
        alert.log()
    elif args.command == 'summary':
        alert.summary()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
