import sys

from git_helper.decorator import handle_error
from git_helper.helper import GitHelper
from git_helper.parser import Parser


@handle_error
def main():
    parser = Parser(["commit", "pr"])
    args = parser.parse()

    helper = GitHelper(args)
    if args.command == "commit":
        return helper.generate_commit_message()
    elif args.command == "pr":
        return helper.generate_pr_message()

    return 0


if __name__ == "__main__":
    sys.exit(main())
