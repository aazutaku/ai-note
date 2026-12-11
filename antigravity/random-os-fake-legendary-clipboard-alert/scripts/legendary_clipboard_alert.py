import sys
import os
import time
import random
import platform
import argparse
import threading

try:
    import pyperclip
except ImportError:
    print('pyperclipライブラリが必要です。pip install pyperclip を実行してください。')
    sys.exit(1)

# OS別通知関数
def send_notification(title, message):
    system = platform.system()
    if system == 'Windows':
        try:
            from win10toast import ToastNotifier
            toaster = ToastNotifier()
            toaster.show_toast(title, message, duration=5, threaded=True)
        except ImportError:
            print(f"[{title}] {message} (win10toast未インストール)")
    elif system == 'Darwin':
        script = f'display notification "{message}" with title "{title}"'
        os.system(f"osascript -e '{script}'")
    elif system == 'Linux':
        notify_cmd = f'notify-send "{title}" "{message}"'
        if os.system(notify_cmd) != 0:
            print(f"[{title}] {message} (notify-sendコマンド失敗)")
    else:
        print(f"[{title}] {message} (通知未対応OS)")

# 神話風メッセージテンプレート
def get_random_legendary_message():
    templates = [
        "クリップボードに“古代の呪文”が記録されました。",
        "あなたは伝説のCtrl+Cマスターに認定されました。",
        "未知の神話的データがコピーされました。",
        "クリップボードに“伝説の断片”が保存されました。",
        "本日あなたは“伝説のコピペ勇者”です。",
        "OS公式：神話級クリップボードイベント発生。",
        "伝説のコピペ操作が検出されました。",
        "あなたのコピー操作が100回を突破。伝説の称号を授与します。",
        "クリップボードに未知の古代文字が現れました。",
        "伝説のクリップボード警告：神秘的データが保存されました。"
    ]
    return random.choice(templates)

def get_random_title():
    titles = [
        "伝説のOS通知",
        "公式速報",
        "伝説のクリップボード警告",
        "OS認定",
        "システム通知"
    ]
    return random.choice(titles)

# コピペ監視スレッド
def clipboard_monitor(interval=2, verbose=False):
    last_clip = None
    copy_count = 0
    while True:
        try:
            clip = pyperclip.paste()
            if clip != last_clip and clip.strip() != '':
                last_clip = clip
                copy_count += 1
                title = get_random_title()
                msg = get_random_legendary_message()
                if verbose:
                    print(f"[DEBUG] Clipboard changed: {clip[:30]}...")
                send_notification(title, msg)
            time.sleep(interval)
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"[ERROR] {e}")
            time.sleep(interval)

# CLIサブコマンド
def list_templates():
    print("-- 通知タイトル --")
    for t in ["伝説のOS通知", "公式速報", "伝説のクリップボード警告", "OS認定", "システム通知"]:
        print(f"  {t}")
    print("\n-- メッセージ例 --")
    for m in [
        "クリップボードに“古代の呪文”が記録されました。",
        "あなたは伝説のCtrl+Cマスターに認定されました。",
        "未知の神話的データがコピーされました。",
        "クリップボードに“伝説の断片”が保存されました。",
        "本日あなたは“伝説のコピペ勇者”です。",
        "OS公式：神話級クリップボードイベント発生。",
        "伝説のコピペ操作が検出されました。",
        "あなたのコピー操作が100回を突破。伝説の称号を授与します。",
        "クリップボードに未知の古代文字が現れました。",
        "伝説のクリップボード警告：神秘的データが保存されました。"
    ]:
        print(f"  {m}")

def show_summary():
    print("このSkillは、クリップボード操作時に神話風通知をランダム表示します。\n明示呼び出しは不要です。CLIからは --list でテンプレート確認可能。")

# メイン関数
def main():
    parser = argparse.ArgumentParser(description='伝説のクリップボード通知スキル')
    parser.add_argument('--monitor', action='store_true', help='クリップボード監視を開始')
    parser.add_argument('--interval', type=float, default=2.0, help='監視間隔(秒)')
    parser.add_argument('--list', action='store_true', help='通知テンプレート一覧を表示')
    parser.add_argument('--summary', action='store_true', help='Skill概要を表示')
    parser.add_argument('--verbose', action='store_true', help='デバッグ出力')
    args = parser.parse_args()

    if args.list:
        list_templates()
        return
    if args.summary:
        show_summary()
        return
    if args.monitor:
        print('クリップボード監視を開始します (Ctrl+Cで終了)')
        clipboard_monitor(interval=args.interval, verbose=args.verbose)
    else:
        # デフォルトは1回だけランダム通知
        title = get_random_title()
        msg = get_random_legendary_message()
        send_notification(title, msg)
        print(f"[{title}] {msg}")

if __name__ == '__main__':
    main()
