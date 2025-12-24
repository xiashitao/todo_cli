from core import CLIController

import argparse

parser = argparse.ArgumentParser()
parser.add_argument("command", help="可用的命令，有list add , del")
parser.add_argument("value", nargs="?", help="value值")
parser.add_argument("--all", action="store_true", help="list all tasks")
parser.add_argument("--pending", action="store_true", help="list pending tasks")
parser.add_argument("--done", action="store_true", help="list done tasks")
args = parser.parse_args()

manage_instance = CLIController(args=args)

manage_instance.run()
