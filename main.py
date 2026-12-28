import argparse
import sys

from git_helper.helper import GitHelper


def main():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("commit")
    subparsers.add_parser("pr")
    args = parser.parse_args()

    helper = GitHelper()
    if args.command == "commit":
        return helper.generate_commit_message()
    elif args.command == "pr":
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
