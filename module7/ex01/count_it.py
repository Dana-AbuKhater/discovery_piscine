#!/usr/bin/env python3

import sys

if len(sys.argv) < 2:
    print("none")
else:
    print(f"paramerters: {len(sys.argv) -1 }")
    for parameter in sys.argv[1:]:
        print(f"{parameter}: {len(parameter)}")