from time import time

def do1(line):
		chars = set(i for i in line if i != '?')
		l = len(chars)
		if l == 0:
			return 1
		while True:
			code = [0 for _ in range(l)]
			worked = True
			for (i, c) in enumerate(line):
				if (c == '?'):
					continue
				index = i % l
				if code[index] == 0:
					code[index] = c
					continue
				elif code[index] == c:
					continue
				worked = False
				break
			if worked:
				return l
			l += 1

def p1(filename):
	total = 0

	with open(filename) as fd:
		for line in fd:
			a = do1(line.strip())
			total += a

	return total

def p2(filename):
	with open(filename) as fd:
		line = fd.read().replace("\n", "")
		return do1(line)

if __name__ == "__main__":
	start = time()
	result = p1("input.txt")
	end = time()
	print(f"Part 1, Result: {result}, Time: {(end - start) * 1000}ms")
	start = time()
	result = p2("input.txt")
	end = time()
	print(f"Part 2, Result: {result}, Time: {(end - start) * 1000}ms")