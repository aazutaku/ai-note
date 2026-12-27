import sys
import argparse
import random
import os
import subprocess
import platform
try:
    import notify2
except ImportError:
    notify2 = None

FORTUNES = [
    {'luck': '大吉（動作安定）', 'item': 'USB扇風機', 'lang': 'Brainfuck', 'msg': 'バグは宇宙の意思'},
    {'luck': '中吉（たまに落ちる）', 'item': '光るマウス', 'lang': 'Python', 'msg': 'main関数は心の拠り所'},
    {'luck': '小吉（警告多め）', 'item': 'カラフルLANケーブル', 'lang': 'Perl', 'msg': '正規表現は万能薬'},
    {'luck': '吉（動作未確認）', 'item': '3.5インチFD', 'lang': 'COBOL', 'msg': 'printfは世界を救う'},
    {'luck': '末吉（謎挙動）', 'item': '古いマザーボード', 'lang': 'Java', 'msg': 'public static void main'},
    {'luck': '凶（バグ召喚）', 'item': '謎のジャンパピン', 'lang': 'C++', 'msg': '未定義動作は運命'},
    {'luck': '大凶（OSクラッシュ）', 'item': '割れたCD-R', 'lang': 'Assembly', 'msg': 'NOPは人生の余白'},
    {'luck': '超吉（神アップデート）', 'item': 'RGBキーボード', 'lang': 'Go', 'msg': 'fmt.Printlnは正義'},
    {'luck': '平（何も起きない）', 'item': '無地Tシャツ', 'lang': 'Rust', 'msg': '所有権は絆'},
    {'luck': '激凶（謎の再起動）', 'item': '電池切れマウス', 'lang': 'Fortran', 'msg': 'gotoは人生の近道'}
]


def random_fortune():
    fortune = random.choice(FORTUNES)
    lines = [
        '[OS公式コミット占い]',
        f'本日の運勢: {fortune["luck"]}',
        f'ラッキーアイテム: {fortune["item"]}',
        f'開運コード言語: {fortune["lang"]}',
        f'謎の一言: 『{fortune["msg"]}』'
    ]
    return '\n'.join(lines)


def notify(fortune_text):
    os_type = platform.system()
    if os_type == 'Linux' and notify2 is not None:
        try:
            notify2.init('OS Fortune Teller')
            n = notify2.Notification('OS公式コミット占い', fortune_text)
            n.show()
        except Exception:
            print(fortune_text)
    elif os_type == 'Darwin':
        try:
            subprocess.run([
                'osascript', '-e',
                f'display notification "{fortune_text}" with title "OS公式コミット占い"'
            ])
        except Exception:
            print(fortune_text)
    elif os_type == 'Windows':
        try:
            import ctypes
            from ctypes import wintypes

            class NOTIFYICONDATA(ctypes.Structure):
                _fields_ = [
                    ('cbSize', wintypes.DWORD),
                    ('hWnd', wintypes.HWND),
                    ('uID', wintypes.UINT),
                    ('uFlags', wintypes.UINT),
                    ('uCallbackMessage', wintypes.UINT),
                    ('hIcon', wintypes.HICON),
                    ('szTip', wintypes.WCHAR * 128),
                    ('dwState', wintypes.DWORD),
                    ('dwStateMask', wintypes.DWORD),
                    ('szInfo', wintypes.WCHAR * 256),
                    ('uTimeoutOrVersion', wintypes.UINT),
                    ('szInfoTitle', wintypes.WCHAR * 64),
                    ('dwInfoFlags', wintypes.DWORD),
                    ('guidItem', wintypes.BYTE * 16),
                    ('hBalloonIcon', wintypes.HICON)
                ]
            # Windows通知は省略しprintで代用
            print(fortune_text)
        except Exception:
            print(fortune_text)
    else:
        print(fortune_text)


def log_fortune(fortune_text, log_path=None):
    if log_path:
        try:
            with open(log_path, 'a', encoding='utf-8') as f:
                f.write(fortune_text + '\n---\n')
        except Exception as e:
            print(f'ログファイル書き込み失敗: {e}')


def list_fortunes(log_path):
    if not log_path or not os.path.exists(log_path):
        print('ログファイルが存在しません')
        return
    try:
        with open(log_path, 'r', encoding='utf-8') as f:
            print(f.read())
    except Exception as e:
        print(f'ログファイル読み込み失敗: {e}')


def summary_fortunes(log_path):
    if not log_path or not os.path.exists(log_path):
        print('ログファイルが存在しません')
        return
    luck_count = {}
    try:
        with open(log_path, 'r', encoding='utf-8') as f:
            for line in f:
                if line.startswith('本日の運勢:'):
                    luck = line.strip().split(':', 1)[1]
                    luck_count[luck] = luck_count.get(luck, 0) + 1
        print('運勢サマリー:')
        for luck, count in luck_count.items():
            print(f'{luck}: {count}回')
    except Exception as e:
        print(f'サマリー生成失敗: {e}')


def main():
    parser = argparse.ArgumentParser(description='OS公式コミット占い通知')
    subparsers = parser.add_subparsers(dest='command')

    parser_log = subparsers.add_parser('log', help='commit占いを表示しログに追加')
    parser_log.add_argument('--log-path', type=str, default=None, help='占いログファイルパス')

    parser_list = subparsers.add_parser('list', help='占いログを一覧表示')
    parser_list.add_argument('--log-path', type=str, default=None, help='占いログファイルパス')

    parser_summary = subparsers.add_parser('summary', help='運勢サマリーを表示')
    parser_summary.add_argument('--log-path', type=str, default=None, help='占いログファイルパス')

    args = parser.parse_args()

    if args.command == 'log' or args.command is None:
        fortune_text = random_fortune()
        notify(fortune_text)
        log_fortune(fortune_text, args.log_path if hasattr(args, 'log_path') else None)
    elif args.command == 'list':
        list_fortunes(args.log_path)
    elif args.command == 'summary':
        summary_fortunes(args.log_path)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
