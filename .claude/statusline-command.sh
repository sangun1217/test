#!/bin/sh
input=$(cat)
branch=$(git -C "$(echo "$input" | python -c "import sys,json; print(json.loads(sys.stdin.read()).get('cwd',''))")" branch --show-current 2>/dev/null)
python -c "
import sys, json
data = json.loads('''$input''')
cwd = data.get('cwd', '')
model = data.get('model', {}).get('display_name', '')
used = data.get('context_window', {}).get('used_percentage')
branch = '$branch'
branch_str = f' ({branch})' if branch else ''
if used is not None:
    print(f'{cwd}{branch_str} | {model} | Context: {used:.0f}% used', end='')
else:
    print(f'{cwd}{branch_str} | {model}', end='')
"
