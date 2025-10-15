import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--cot_prompt_type', type=int, default=0)
args = parser.parse_args()

print(args.cot_prompt_type)

args.cot_prompt_type = 1

print(args.cot_prompt_type)