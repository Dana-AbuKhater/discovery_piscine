#!/usr/bin/env py

import sys

parameters = sys.argv[1:]
if not parameters :
    print("none")
else:
    for p in parameters:
        if p.find("ism", len(p) - 3) == -1:
            print(f"{p}ism")
