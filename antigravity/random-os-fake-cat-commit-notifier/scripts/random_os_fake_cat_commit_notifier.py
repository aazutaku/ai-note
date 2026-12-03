import os
import sys
import random
import argparse
import subprocess
import platform

try:
    import notify2
except ImportError:
    notify2 = None

CAT_SOUNDS = [
    'にゃーん！',
    'シャー！',
    'ごろごろ……',
    'みゃっ！',
    'ふみふみ…',
    'ニャッ！',
    'ニャーン',
    'ミャー',
    'ぷるるる',
    'カリカリ…',
    'スリスリ',
    'パタパタ',
    'フーッ',
    'クルル…',
    'ゴロゴロゴロ',
    'プスー',
    'にゃっ',
    'ミャッ',
    'シャー',
    'ふぁぁ…',
    'チラッ'
]

NOTIFIER_TITLE = 'Cat Notifier'


def is_git_repo():
    try:
        subprocess.check_output(['git', 'rev-parse', '--is-inside-work-tree'], stderr=subprocess.DEVNULL)
        return True
    except subprocess.CalledProcessError:
        return False


def get_random_cat_sound():
    return random.choice(CAT_SOUNDS)


def notify_desktop(message):
    sys_platform = platform.system()
    if sys_platform == 'Linux' and notify2:
        notify2.init(NOTIFIER_TITLE)
        n = notify2.Notification(NOTIFIER_TITLE, message)
        n.show()
    elif sys_platform == 'Darwin':
        # macOS notification
        try:
            script = f'display notification "{message}" with title "{NOTIFIER_TITLE}"'
            subprocess.run(['osascript', '-e', script], check=True)
        except Exception:
            print(f'[{NOTIFIER_TITLE}] {message}')
    elif sys_platform == 'Windows':
        try:
            from win10toast import ToastNotifier
            toaster = ToastNotifier()
            toaster.show_toast(NOTIFIER_TITLE, message, duration=3)
        except ImportError:
            print(f'[{NOTIFIER_TITLE}] {message}')
    else:
        print(f'[{NOTIFIER_TITLE}] {message}')


def notify_terminal(message):
    print(f'[{NOTIFIER_TITLE}] {message}')


def log_event(sound):
    log_path = os.path.expanduser('~/.cat_commit_notifier.log')
    with open(log_path, 'a', encoding='utf-8') as f:
        f.write(f'{sound}\n')


def list_log():
    log_path = os.path.expanduser('~/.cat_commit_notifier.log')
    if not os.path.exists(log_path):
        print('No log found.')
        return
    with open(log_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for idx, line in enumerate(lines, 1):
        print(f'{idx}: {line.strip()}')


def summary_log():
    log_path = os.path.expanduser('~/.cat_commit_notifier.log')
    if not os.path.exists(log_path):
        print('No log found.')
        return
    counter = {}
    with open(log_path, 'r', encoding='utf-8') as f:
        for line in f:
            sound = line.strip()
            counter[sound] = counter.get(sound, 0) + 1
    print('Cat sound summary:')
    for sound, count in sorted(counter.items(), key=lambda x: -x[1]):
        print(f'{sound}: {count}回')


def main():
    parser = argparse.ArgumentParser(description='Random OS Fake Cat Commit Notifier')
    subparsers = parser.add_subparsers(dest='command')

    parser_log = subparsers.add_parser('log', help='Show cat sound log')
    parser_list = subparsers.add_parser('list', help='List all cat sound notifications')
    parser_summary = subparsers.add_parser('summary', help='Show summary of cat sounds')

    args = parser.parse_args()

    if args.command == 'log' or args.command == 'list':
        list_log()
        return
    elif args.command == 'summary':
        summary_log()
        return

    # Default: commit hook mode
    if not is_git_repo():
        print('Not in a git repository. Exiting.')
        sys.exit(1)
    sound = get_random_cat_sound()
    try:
        notify_desktop(sound)
    except Exception:
        notify_terminal(sound)
    log_event(sound)

if __name__ == '__main__':
    main()
