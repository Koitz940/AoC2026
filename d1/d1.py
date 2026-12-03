from time import time

def p1(filename):
	hist = dict()
	with open(filename) as fd:
		for line in fd:
			hist[int(line.strip())] = hist.get(int(line.strip()), 0) + 1

	l = [(i, hist[i]) for i in hist]
	l.sort(key=lambda x: x[1], reverse=True)
	return l[0][0] * l[1][0] * l[2][0]

def p2(filename):
	hist = dict()
	with open(filename) as fd:
		for line in fd:
			hist[int(line.strip())] = hist.get(int(line.strip()), 0) + 1

	l = [(i, hist[i]) for i in hist]
	l.sort(key=lambda x: x[1])
	return l[0][0] * l[1][0] * l[2][0]

if __name__ == "__main__":
	start = time()
	result = p1("input.txt")
	end = time()
	print(f"Part 1, Result: {result}, Time: {(end - start) * 1000}ms")
	start = time()
	result = p2("input.txt")
	end = time()
	print(f"Part 2, Result: {result}, Time: {(end - start) * 1000}ms")
