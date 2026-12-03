from time import time

def p1(filename):
	squares = []
	squares_set = set()
	with open(filename) as fd:
		i = 0
		for line in fd:
			for (j, c) in enumerate(line):
				if c == '#':
					squares.append((i, j))
					squares_set.add((i, j))
			i += 1
	total = 0

	for (i, s1) in enumerate(squares[:-1]):
		for s2 in squares[i + 1:]:
			if s1[0] != s2[0] and s1[1] != s2[1] and (s1[0], s2[1]) in squares_set and (s2[0], s1[1]) in squares_set and s1[0] - s2[0] == s1[1] - s2[1]:
				total += 1

	return total

def p2(filename):
	squares = []
	squares_set = set()
	with open(filename) as fd:
		i = 0
		for line in fd:
			for (j, c) in enumerate(line):
				if c == '#':
					squares.append((i, j))
					squares_set.add((i, j))
			i += 1
	total = 0

	for (i, s1) in enumerate(squares[:-1]):
		for s2 in squares[i + 1:]:
			if s1[0] >= s2[0] or s1[1] > s2[1]:
				continue
			if (s1[0] + s2[0] + s1[1] + s2[1]) % 2:
				continue

			m2 = (s1[0] + s2[0], s1[1] + s2[1])
			dj = (s2[1] - s1[1], s1[0] - s2[0])

			needed1 = ((m2[0] + dj[0]) // 2, (m2[1] + dj[1]) // 2)
			needed2 = ((m2[0] - dj[0]) // 2, (m2[1] - dj[1]) // 2)

			if (needed1) in squares_set and (needed2) in squares_set:
				total += 1

	return total


if __name__ == "__main__":
	start = time()
	result = p1("input.txt")
	end = time()
	print(f"Part 1, Result: {result}, Time: {(end - start) * 1000}ms")
	start = time()
	result = p2("input.txt")
	end = time()
	print(f"Part 2, Result: {result}, Time: {(end - start) * 1000}ms")