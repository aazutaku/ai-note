import random
import sys
import argparse
import datetime

ANCIENT_PERIODS = [
    ("紀元前200年", "青銅器時代のバッファオーバーフロー脆弱性修正"),
    ("中世ヨーロッパ", "錬金術的メモリ最適化"),
    ("江戸時代", "忍者型マルウェアの侵入防止"),
    ("ルネサンス期", "UI枠の装飾追加"),
    ("古代ローマ", "コロッセオ型プロセス管理"),
    ("明治維新", "蒸気機関によるCPU冷却"),
    ("22世紀", "量子バグフィックス"),
    ("弥生時代", "土器キャッシュ最適化"),
    ("未来紀元3000年", "タイムトラベル同期パッチ"),
    ("昭和初期", "タイプライター互換性修正"),
    ("呪術時代", "呪術的メモリリーク修正"),
    ("哲学時代", "パラドックス検出アルゴリズム"),
    ("戦国時代", "家紋認証強化"),
    ("石器時代", "打製石器によるI/O高速化"),
    ("宇宙世紀", "重力波ノイズフィルタ"),
]

SIDE_EFFECTS = [
    "霊的プロセスが安定化",
    "副作用: 記憶領域が哲学的に拡張",
    "副作用: タイムラインが収束",
    "副作用: システムに神秘的な安定性が付与",
    "副作用: 並列宇宙間のデータ競合を抑制",
    "副作用: 忍者型プロセスが不可視化",
    "副作用: ユーザーの混乱度が上昇",
    "副作用: ログに不可解な記録が残る",
    "副作用: 霊的セキュリティレベル向上",
    "副作用: 古代言語による警告が増加",
    "副作用: ウィンドウ枠が豪華になる",
    "副作用: タイムトラベル検出機能が有効化",
    "副作用: 哲学的エラーの頻度が減少",
]

PATCH_TITLES = [
    "セキュリティパッチ",
    "互換性アップデート",
    "UI改善パッチ",
    "バグフィックス",
    "安定性向上パッチ",
    "パフォーマンス最適化",
    "呪術的パッチ",
    "哲学的修正",
    "タイムライン修正",
    "家紋認証強化",
]

def random_patch_notice():
    period, content = random.choice(ANCIENT_PERIODS)
    title = random.choice(PATCH_TITLES)
    message = f"{period}の{title}が適用されました。内容: {content}"
    # 50%で副作用を付与
    if random.random() < 0.5:
        side = random.choice(SIDE_EFFECTS)
        message += f"\n{side}"
    return message

def notify_terminal():
    notice = random_patch_notice()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[Patch Notice] {notice}")
    return notice

def log_notice(logfile):
    notice = random_patch_notice()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(logfile, 'a', encoding='utf-8') as f:
        f.write(f"[{now}] {notice}\n")
    print(f"[Patch Notice] {notice}")
    return notice

def list_log(logfile, count=10):
    try:
        with open(logfile, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines[-count:]:
                print(line.strip())
    except FileNotFoundError:
        print("ログファイルが存在しません。")

def summary_log(logfile):
    try:
        with open(logfile, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            total = len(lines)
            periods = {}
            for line in lines:
                for period, _ in ANCIENT_PERIODS:
                    if period in line:
                        periods[period] = periods.get(period, 0) + 1
            print(f"通知総数: {total}")
            print("時代別内訳:")
            for period, cnt in periods.items():
                print(f"  {period}: {cnt}回")
    except FileNotFoundError:
        print("ログファイルが存在しません。")

def parse_args():
    parser = argparse.ArgumentParser(description='謎の古代パッチ適用通知を生成・管理します。')
    subparsers = parser.add_subparsers(dest='command')

    parser_notify = subparsers.add_parser('notify', help='ランダムなパッチ通知をターミナルに表示')
    parser_log = subparsers.add_parser('log', help='ランダムなパッチ通知をログファイルに記録')
    parser_log.add_argument('--logfile', default='patch_notices.log', help='ログファイルパス')
    parser_list = subparsers.add_parser('list', help='直近のパッチ通知ログを表示')
    parser_list.add_argument('--logfile', default='patch_notices.log', help='ログファイルパス')
    parser_list.add_argument('--count', type=int, default=10, help='表示件数')
    parser_summary = subparsers.add_parser('summary', help='パッチ通知履歴のサマリを表示')
    parser_summary.add_argument('--logfile', default='patch_notices.log', help='ログファイルパス')
    return parser.parse_args()

if __name__ == '__main__':
    args = parse_args()
    if args.command == 'notify':
        notify_terminal()
    elif args.command == 'log':
        log_notice(args.logfile)
    elif args.command == 'list':
        list_log(args.logfile, args.count)
    elif args.command == 'summary':
        summary_log(args.logfile)
    else:
        print('コマンドを指定してください (notify/log/list/summary)')
