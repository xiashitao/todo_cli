from core import *

# import argparse
from core import manage

import argparse

parser = argparse.ArgumentParser()
parser.add_argument("command", help="可用的命令，有list add , del")
parser.add_argument("value", help="value值")
# parser.add_argument("-l", "--list",type=str, help="内容")
args = parser.parse_args()

result = manage(args)

print(argparse)
