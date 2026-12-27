import sys
import argparse
import random
import os
import datetime
import platform
try:
    import notify2
    NOTIFY_AVAILABLE = True
except ImportError:
    NOTIFY_AVAILABLE = False

FORTUNES = [
    ('大吉', '動作安定'),
    ('中吉', 'やや安定'),
    ('小吉', '油断大敵'),
    ('末吉', '警告多発'),
    ('凶', 'バグ召喚'),
    ('大凶', 'OS再起動')
]

LUCKY_ITEMS = [
    'USB扇風機', '青いLANケーブル', 'カフェイン', '未定義変数', 'エラーコード42',
    'マグカップ', '謎のREADME', '空の.gitignore', 'バグの種', '仮想メモリ'
]

LUCKY_LANGS = [
    'Python', 'Rust', 'Go', 'Perl', 'Brainfuck', 'COBOL', 'Ruby', 'JavaScript',
    'Haskell', 'C++', 'TypeScript', 'Elixir'
]

LUCKY_CODES = [
    'print("運気UP!")',
    'fn main() { println!("運気UP!"); }',
    'console.log("ラッキー!");',
    'puts "大吉!"',
    '10 PRINT "GOOD FORTUNE"',
    'SELECT * FROM luck;',
    'echo "運勢: 大吉"',
    'System.out.println("幸運");',
    'let fortune = "小吉";',
    'main = putStrLn "末吉"'
]

ONE_LINERS = [
    '今日のバグは明日の糧',
    'OSの気まぐれに注意',
    'コミットは慎重に',
    'ラッキーコードで運気上昇',
    'バグもまた運命',
    'テストは裏切らない',
    '運勢は自分で変えよう',
    'コードレビュー推奨',
    'デプロイ前に深呼吸',
    '運気は気分次第'
]

LOG_FILE = os.path.expanduser('~/.commit_fortune_log')


def generate_fortune():
    fortune, meaning = random.choice(FORTUNES)
    item = random.choice(LUCKY_ITEMS)
    lang = random.choice(LUCKY_LANGS)
    code = random.choice(LUCKY_CODES)
    one_liner = random.choice(ONE_LINERS)
    return {
        'fortune': fortune,
        'meaning': meaning,
        'item': item,
        'lang': lang,
        'code': code,
        'one_liner': one_liner
    }

def format_fortune(f):
    lines = [
        '=== OS公式コミット占い ===',
        f'本日の運勢: {f["fortune"]}（{f["meaning"]}）',
        f'ラッキーアイテム: {f["item"]}',
        f'開運言語: {f["lang"]}',
        '謎の開運コード:',
        f'  {f["code"]}',
        f'一言: {f["one_liner"]}',
        '========================='
    ]
    return '\n'.join(lines)

def notify_fortune(msg):
    if NOTIFY_AVAILABLE:
        notify2.init('Commit Fortune Teller')
        n = notify2.Notification('コミット占い', msg)
        n.set_timeout(5000)
        n.show()
    else:
        pass  # 通知ライブラリ未導入時は何もしない

def log_fortune(msg):
    try:
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            ts = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            f.write(f'[{ts}]\n{msg}\n')
    except Exception as e:
        print(f'ログ保存失敗: {e}', file=sys.stderr)

def list_log():
    if not os.path.exists(LOG_FILE):
        print('ログがありません')
        return
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        print(f.read())

def summary_log():
    if not os.path.exists(LOG_FILE):
        print('ログがありません')
        return
    counts = {}
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            if line.startswith('本日の運勢: '):
                fortune = line.split(':', 1)[1].split('（')[0].strip()
                counts[fortune] = counts.get(fortune, 0) + 1
    print('=== 運勢別集計 ===')
    for k, v in counts.items():
        print(f'{k}: {v}回')


def main():
    parser = argparse.ArgumentParser(description='コミット占い通知スクリプト')
    subparsers = parser.add_subparsers(dest='command')

    parser_log = subparsers.add_parser('log', help='過去の占いログを表示')
    parser_summary = subparsers.add_parser('summary', help='運勢別集計')
    parser_run = subparsers.add_parser('run', help='占いを実行し通知')
    parser_run.add_argument('--no-notify', action='store_true', help='デスクトップ通知を無効化')
    parser_run.add_argument('--no-log', action='store_true', help='ログ保存を無効化')

    args = parser.parse_args()

    if args.command == 'log':
        list_log()
    elif args.command == 'summary':
        summary_log()
    else:
        fortune = generate_fortune()
        msg = format_fortune(fortune)
        print(msg)
        if not (hasattr(args, 'no_notify') and args.no_notify):
            notify_fortune(f'本日の運勢: {fortune["fortune"]}\n{fortune["one_liner"]}')
        if not (hasattr(args, 'no_log') and args.no_log):
            log_fortune(msg)

if __name__ == '__main__':
    main()
