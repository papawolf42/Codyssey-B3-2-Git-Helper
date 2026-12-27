import argparse
import sys


def main():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("commit")
    subparsers.add_parser("pr")
    args = parser.parse_args()

    if args.command == "commit":
        pass
    elif args.command == "pr":
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
