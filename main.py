import sys

from git_helper.helper import GitHelper
from git_helper.parser import Parser


def main():
    parser = Parser(["commit", "pr"])
    args = parser.parse()

    helper = GitHelper()
    if args.command == "commit":
        return helper.generate_commit_message()
    elif args.command == "pr":
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
