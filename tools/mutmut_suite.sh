#!/bin/bash
# usage: mut.sh <test_dir> <out_file>  -- mutmut on calc.py using only <test_dir>
SRC=$(cd "$(dirname "$0")/.." && pwd); T=$1; OUT=$2; W=$(mktemp -d /tmp/mut_XXXX)
cp $SRC/calc.py $W/; cp -r $SRC/$T $W/tests; rm -rf $W/tests/__pycache__
printf '[mutmut]\nsource_paths=calc.py\npytest_add_cli_args_test_selection=tests/\n' > $W/setup.cfg
cd $W && { [ -n "$VIRTUAL_ENV" ] || . $SRC/venv/bin/activate; } && mutmut run >/dev/null 2>&1
{ echo "# mutmut 3.10.0, calc.py, тест: $T"
  mutmut results --all true 2>/dev/null | awk -F': ' '{print $NF}' | sort | uniq -c
  echo; echo "# Амьд үлдсэн мутантууд:"
  for m in $(mutmut results 2>/dev/null | awk -F: '/survived/{print $1}'); do mutmut show $m 2>/dev/null | grep -E '^[-+][^-+]' ; echo "  ($m)"; done
} > $OUT
head -4 $OUT
