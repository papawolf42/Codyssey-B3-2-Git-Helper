import argparse


class Parser:
    def __init__(self, commands):
        self.parser = argparse.ArgumentParser()
        subparsers = self.parser.add_subparsers(dest="command", required=True)
        for command in commands:
            subparser = subparsers.add_parser(command)
            subparser.add_argument("--model", help="사용할 모델 (기본값: .env의 모델)")
            subparser.add_argument(
                "--temperature",
                type=float,
                default=0.2,
                help="낮을수록 일정하고 높을수록 다양한 결과 (기본값: %(default)s)",
            )
            subparser.add_argument(
                "--max-tokens",
                type=int,
                default=4000,
                help="AI 응답의 최대 토큰 수 (기본값: %(default)s)",
            )
            subparser.add_argument(
                "--safe-mode",
                action="store_true",
                help="diff의 민감정보(API 키, 이메일 등)를 가리고 전송",
            )

    def parse(self):
        return self.parser.parse_args()
