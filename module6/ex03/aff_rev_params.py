#!/usr/bin/env python3

import sys

parameters = sys.argv[1:]
if len(parameters) < 2:
    print("none")
else:
    for p in reversed(parameters):
        print(p)