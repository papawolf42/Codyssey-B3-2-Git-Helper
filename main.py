import argparse
import sys

from git_helper.git import git_diff, git_status


def main():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("commit")
    subparsers.add_parser("pr")
    args = parser.parse_args()

    if args.command == "commit":
        result = git_status()
        print(result.stdout)

        diff_result = git_diff()
        print(diff_result.stdout)
    elif args.command == "pr":
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
