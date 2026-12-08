from time import time
import math

def find(target, string):
	s = len(string)
	n = math.ceil(math.sqrt(1/4 + 2*target - 2*s) - 1/2)
	while target > s:
		n = math.ceil(math.sqrt(1/4 + 2*target - 2*s) - 1/2)
		l = s + (n * (n + 1)) // 2 - target 
		target = l + n

	return string[target - 1]

def p1(filename):
	seed = ""
	start = 0
	l = 0
	with open(filename) as fd:
		seed = fd.readline().strip().split()[1]
		start = int(fd.readline().strip().split()[2])
		l = int(fd.readline().strip().split()[2])

	return "".join([find(start + i, seed) for i in range(l)])


def p2(filename):
	seed = ""
	start = 0
	l = 0
	with open(filename) as fd:
		seed = fd.readline().strip().split()[1]
		start = int(fd.readline().strip().split()[2]) + 100000000000000
		l = int(fd.readline().strip().split()[2])

	return  "".join([find(start + i, seed) for i in range(l)])


if __name__ == "__main__":
	start = time()
	result = p1("input.txt")
	end = time()
	print(f"Part 1, Result: {result}, Time: {(end - start) * 1000}ms")
	start = time()
	result = p2("input.txt")
	end = time()
	print(f"Part 2, Result: {result}, Time: {(end - start) * 1000}ms")