import argparse


class Parser:
    def __init__(self, commands):
        self.parser = argparse.ArgumentParser()
        subparsers = self.parser.add_subparsers(dest="command", required=True)
        for command in commands:
            subparsers.add_parser(command)

    def parse(self):
        return self.parser.parse_args()
