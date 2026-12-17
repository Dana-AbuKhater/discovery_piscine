#!/usr/bin/env python3

import sys


# if len(sys.argv) != 2:
#     print("none")
# else:
#     z_count = 0
#     for character in sys.argv[1]:
#         if character == "z":
#             print("z", end="")
#             z_count += 1

#     if z_count == 0:
#         print("none")
#     else:
#         print()

if len(sys.argv) != 2:
    print("none")
else:
    z_count = 0
    for c in sys.argv[1]:
        if c == "z":
            print(c,end="")
            z_count +=1
    if z_count ==0:
        print("none")
