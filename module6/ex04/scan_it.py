#!/usr/bin/env python3

import re
import sys


if len(sys.argv) != 3:
    print("none")
else:
    occurrences = re.findall(re.escape(sys.argv[1]), sys.argv[2])
    if occurrences:
        print(len(occurrences))
    else:
        print("none")