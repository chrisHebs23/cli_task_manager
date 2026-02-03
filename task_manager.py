import argparse
import datetime
from pathlib import Path

parser = argparse.ArgumentParser(prog='')

parser.add_argument("path")

parser.add_argument("-l", "--long", action="store_true")

args = parser.parse_args()


target_dir = Path(args.path)