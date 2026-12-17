#!/usr/bin/env python3
"""NEIS 기준 바이트 계산기.

규칙: 한글 등 비ASCII 문자 3바이트, 영문·숫자·공백·ASCII 기호 1바이트, 줄바꿈 2바이트.

사용법:
    python3 neis_bytes.py 파일.txt [--limit 1500]
    echo "문장" | python3 neis_bytes.py --limit 1500
"""
import argparse
import sys


def neis_bytes(text: str) -> int:
    text = text.replace("\r\n", "\n")
    total = 0
    for ch in text:
        if ch == "\n":
            total += 2
        elif ord(ch) < 128:
            total += 1
        else:
            total += 3
    return total


def main() -> int:
    p = argparse.ArgumentParser(description="NEIS 바이트 계산")
    p.add_argument("file", nargs="?", help="텍스트 파일 (없으면 표준입력)")
    p.add_argument("--limit", type=int, default=None, help="한도 바이트 (예: 1500)")
    args = p.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()
    text = text.rstrip("\n")

    b = neis_bytes(text)
    print(f"글자 수: {len(text)}자 / NEIS 바이트: {b}")
    if args.limit:
        diff = args.limit - b
        status = "이내" if diff >= 0 else "초과"
        print(f"한도 {args.limit}바이트 {status} ({'+' if diff >= 0 else ''}{diff})")
        return 0 if diff >= 0 else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
