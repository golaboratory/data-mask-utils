import sys


def main():
    if len(sys.argv) != 3:
        print(f"使い方: python {sys.argv[0]} <テキストファイル> <置換文字列>", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    replacement = sys.argv[2]

    lines = []
    with open(filepath, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n\r')
            lines.append(replacement if line else '')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
