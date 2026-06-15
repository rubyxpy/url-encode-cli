#!/usr/bin/env python3
"""URL encoding and decoding CLI tool."""

import sys
import argparse
from urllib.parse import quote, unquote, quote_plus, unquote_plus


def encode_url(text, mode='standard', safe=''):
    """Encode text for URL usage."""
    if mode == 'plus':
        return quote_plus(text, safe=safe)
    return quote(text, safe=safe)


def decode_url(text, mode='standard'):
    """Decode URL-encoded text."""
    if mode == 'plus':
        return unquote_plus(text)
    return unquote(text)


def main():
    parser = argparse.ArgumentParser(
        description='URL encode/decode strings from command line',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  url_encode.py encode "hello world"
  url_encode.py decode "hello%20world"
  url_encode.py encode --plus "hello world"
  echo "hello world" | url_encode.py encode
        """)
    
    parser.add_argument('action', choices=['encode', 'decode'],
                        help='Action to perform')
    parser.add_argument('text', nargs='?',
                        help='Text to encode/decode (reads from stdin if omitted)')
    parser.add_argument('--plus', action='store_true',
                        help='Use plus encoding (spaces as +)')
    parser.add_argument('--safe', default='',
                        help='Characters to not encode (encode only)')
    
    args = parser.parse_args()
    
    # Get input text
    if args.text:
        text = args.text
    else:
        if sys.stdin.isatty():
            parser.print_help()
            sys.exit(1)
        text = sys.stdin.read().strip()
    
    # Process
    mode = 'plus' if args.plus else 'standard'
    
    if args.action == 'encode':
        result = encode_url(text, mode=mode, safe=args.safe)
    else:
        result = decode_url(text, mode=mode)
    
    print(result)


if __name__ == '__main__':
    main()