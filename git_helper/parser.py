import argparse


class Parser:
    def __init__(self, commands):
        self.parser = argparse.ArgumentParser()
        subparsers = self.parser.add_subparsers(dest="command", required=True)
        for command in commands:
            subparser = subparsers.add_parser(command)
            subparser.add_argument(
                "--safe-mode",
                action="store_true",
                help="diff의 민감정보(API 키, 이메일 등)를 가리고 전송",
            )

    def parse(self):
        return self.parser.parse_args()
