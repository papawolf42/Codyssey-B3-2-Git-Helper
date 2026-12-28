import argparse
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("commit")
    subparsers.add_parser("pr")
    args = parser.parse_args()

    if args.command == "commit":
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        print(result.stdout)

        diff_result = subprocess.run(
            ["git", "diff"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        print(diff_result.stdout)
    elif args.command == "pr":
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
