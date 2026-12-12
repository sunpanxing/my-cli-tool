#!/usr/bin/env python3
"""my-cli-tool：一个最小可用的命令行工具骨架。"""

import argparse
import sys
from datetime import datetime

__version__ = "0.1.0"


def cmd_hello(args):
    print(f"Hello, {args.name or 'world'}!")
    return 0


def cmd_time(args):
    fmt = "%Y-%m-%dT%H:%M:%S%z" if args.iso else "%Y-%m-%d %H:%M:%S"
    print(datetime.now().astimezone().strftime(fmt))
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="mycli",
        description="一个最小可用的命令行工具骨架",
    )
    parser.add_argument(
        "-v", "--version", action="version", version=f"mycli {__version__}"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_hello = sub.add_parser("hello", help="打印问候语")
    p_hello.add_argument("name", nargs="?", help="要问候的名字")
    p_hello.set_defaults(func=cmd_hello)

    p_time = sub.add_parser("time", help="打印当前时间")
    p_time.add_argument("--iso", action="store_true", help="以 ISO 8601 格式输出")
    p_time.set_defaults(func=cmd_time)

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())