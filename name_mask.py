import sys


def mask_name(name):
    """名前の文字を1文字飛ばしで●に変換する（スペースはカウントしない）"""
    result = []
    count = 0  # スペース以外の文字カウント
    for ch in name:
        if ch in (' ', '\u3000'):  # 半角・全角スペースはそのまま
            result.append(ch)
        else:
            if count % 2 == 1:  # 奇数番目（0始まり）を●に変換
                result.append('●')
            else:
                result.append(ch)
            count += 1
    return ''.join(result)


def main():
    if len(sys.argv) != 2:
        print(f"使い方: python {sys.argv[0]} <テキストファイル>", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    lines = []
    with open(filepath, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n\r')
            lines.append(mask_name(line) if line else '')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
