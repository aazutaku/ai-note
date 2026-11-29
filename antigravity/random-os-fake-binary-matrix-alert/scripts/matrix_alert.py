import random
import sys
import argparse
import subprocess
import os
import platform
import time

MATRIX_MESSAGES = [
    "あなたの作業領域にバイナリの雨が降り始めました",
    "マトリックス化進行中…各ビットの覚醒に備えよ",
    "警告: システム内で未知のバイナリパターンを検知しました",
    "プロセス空間で01の洪水が発生中",
    "マトリックス・エンティティの活性化を確認",
    "警告: バイナリフローが閾値を超えました",
    "システム・マトリックス警告: ビットの覚醒を検知",
    "仮想領域でビットストームが発生しました",
    "バイナリ・オーバーフロー警告: 再起動は不要です",
    "警告: マトリックス状態への遷移を検出"
]

MATRIX_ASCII_PATTERNS = [
    [
        "01001101 01100001 01110100 01110010 01101001 01111000",
        "10101010 11001100 10101010 11001100 10101010 11001100",
        "01101001 01110010 01111000 01001101 01100001 01110100"
    ],
    [
        "1010101010101010 0101010101010101",
        "1100110011001100 0011001100110011",
        "1010101010101010 0101010101010101"
    ],
    [
        "01101100 01100101 01110110 01100101 01101100",
        "10011001 01100110 10011001 01100110",
        "01101100 01100101 01110110 01100101 01101100"
    ],
    [
        "01010101 10101010 01010101 10101010",
        "11110000 00001111 11110000 00001111",
        "01010101 10101010 01010101 10101010"
    ]
]

MATRIX_FOOTERS = [
    "各ビットの覚醒に備えよ",
    "マトリックスの拡張が完了しました",
    "バイナリの雨は止みません",
    "マトリックス状態が安定しました",
    "警告は自動的に消去されます"
]

def random_matrix_alert():
    header = random.choice(MATRIX_MESSAGES)
    ascii_art = random.choice(MATRIX_ASCII_PATTERNS)
    footer = random.choice(MATRIX_FOOTERS)
    lines = [header, ""] + ascii_art + ["", footer]
    return "\n".join(lines)

def send_desktop_notification(title, message):
    system = platform.system()
    try:
        if system == "Linux":
            # Try notify-send
            subprocess.run([
                "notify-send", title, message
            ], check=True)
        elif system == "Darwin":
            # macOS notification via osascript
            script = f'display notification "{message}" with title "{title}"'
            subprocess.run([
                "osascript", "-e", script
            ], check=True)
        elif system == "Windows":
            # Use Toast notification via Powershell
            powershell_script = f"[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; " \
                f"$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02); " \
                f"$textNodes = $template.GetElementsByTagName('text'); " \
                f"$textNodes.Item(0).AppendChild($template.CreateTextNode('{title}')) > $null; " \
                f"$textNodes.Item(1).AppendChild($template.CreateTextNode('{message}')) > $null; " \
                f"$toast = [Windows.UI.Notifications.ToastNotification]::new($template); " \
                f"$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('MatrixAlert'); " \
                f"$notifier.Show($toast);"
            subprocess.run([
                "powershell", "-Command", powershell_script
            ], check=True)
        else:
            print("[WARN] Unsupported OS for desktop notifications.")
    except Exception as e:
        print(f"[ERROR] Failed to send desktop notification: {e}")

def print_terminal_alert(alert_text):
    border = "=" * 60
    print(f"\n{border}\n{alert_text}\n{border}\n")

def main():
    parser = argparse.ArgumentParser(description="Random OS Fake Binary Matrix Alert")
    parser.add_argument("--mode", choices=["terminal", "desktop", "both"], default="terminal",
                        help="通知の出力先 (terminal/desktop/both)")
    parser.add_argument("--count", type=int, default=1, help="通知回数 (デバッグ用)")
    parser.add_argument("--interval", type=float, default=0.0, help="通知間隔秒 (複数回時)")
    parser.add_argument("--log", action="store_true", help="通知内容を一時ファイルに記録する")
    args = parser.parse_args()

    for i in range(args.count):
        alert_text = random_matrix_alert()
        if args.mode in ("terminal", "both"):
            print_terminal_alert(alert_text)
        if args.mode in ("desktop", "both"):
            send_desktop_notification("マトリックス警告", alert_text.replace("\n", " "))
        if args.log:
            try:
                with open("/tmp/matrix_alert.log", "a", encoding="utf-8") as f:
                    f.write(alert_text + "\n---\n")
            except Exception as e:
                print(f"[ERROR] ログ保存失敗: {e}")
        if args.count > 1 and i < args.count - 1:
            time.sleep(args.interval)

if __name__ == "__main__":
    main()
