#!/usr/bin/env py

import sys

if len(sys.argv) != 3:
    print("none")
else:
    first = int(sys.argv[1])
    second = int(sys.argv[2])
    values = list(range(first, second + 1))
    print(values)
