#!/bin/sh
input=$(cat)
python -c "
import sys, json
data = json.loads('''$input''')
cwd = data.get('cwd', '')
model = data.get('model', {}).get('display_name', '')
used = data.get('context_window', {}).get('used_percentage')
if used is not None:
    print(f'{cwd} | {model} | Context: {used:.0f}% used', end='')
else:
    print(f'{cwd} | {model}', end='')
"
