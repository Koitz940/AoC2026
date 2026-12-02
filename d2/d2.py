from time import time

def p1(filename):
	map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

	cur = 0
	total = 0
	input = None

	with open(filename) as fd:
		input = fd.read()

	for c in input:
		to_move = (map[c] - cur) % 6
		if to_move <= 0:
			to_move += 6
		total += to_move
		cur = map[c]

	return total

def p2_original(filename):
	counter = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
	map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
	total = 0
	cur = 'r'

	with open(filename) as fd:
		input = fd.read()

	for c in input:
		counter[c] += 1

	for c in "rvbgyo":
		if (counter[c] != 0):
			to_move = map[c] - map[cur]
			if to_move <= 0:
				to_move += 6
			total += to_move
			total += (counter[c] - 1) * 6
			cur = c

	return total

def p2(filename):
	map = {'r': 0, 'o': 5, 'y': 4, 'g': 3, 'b': 2, 'v': 1}
	seen = [False, False, False, False, False, False]

	with open(filename) as fd:
		input = fd.read()

	for c in input:
		seen[map[c]] = True

	first = 0
	while not seen[first] and first < 6:
		first += 1
	last = 5
	while not seen[last] and last > first:
		last -= 1

	return 6 * len(input) - last + first


if __name__ == "__main__":
	start = time()
	result = p1("input.txt")
	end = time()
	print(f"Part 1, Result: {result}, Time: {end - start}")
	start = time()
	result = p2("input.txt")
	end = time()
	print(f"Part 2, Result: {result}, Time: {end - start}")
	start = time()
	result = p2_original("input.txt")
	end = time()
	print(f"Part 2, Result: {result}, Time: {end - start}")