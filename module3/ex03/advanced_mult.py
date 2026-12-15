#!/usr/bin/env py
table=0
while table <=10:
	print(f"Table of {table}: ", end=" ")
	number=0
	while number <= 10:
		result = table * number
		print(result , end=" ")
		number +=1
	print()
	table += 1
