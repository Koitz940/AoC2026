from time import time

def find_middle(grid):
	while len(grid) > 1:
		new_grid = {key: value.copy() for (key, value) in grid.items() if len(value) == 4}
		for i in grid:
			if len(grid[i]) < 4:
				for val in grid[i]:
					if val in new_grid:
						new_grid[val].remove(i)
		grid = new_grid
	
	return list(grid)[0]

def p1(filename):
	grid = dict()
	with open(filename) as fd:
		for line in fd:
			line = line.strip()
			first = int(line[:line.find('-')])
			others = [int(i) for i in line[line.find('-') + 1:].split(",")]
			if first not in grid:
				grid[first] = set()
			for i in others:
				grid[first].add(i)
				if i not in grid:
					grid[i] = set()
				grid[i].add(first)

	return find_middle(grid.copy())

def distance(origin, grid, target):
	seen = set()
	seen.add(origin)
	cur = [origin]

	i = 0
	while target not in cur:
		candiadtes = []
		for candiadte in cur:
			for n in grid[candiadte]:
				if n not in seen:
					seen.add(n)
					candiadtes.append(n)
		cur = candiadtes
		i += 1

	return i

def p2(filename):
	grid = dict()
	with open(filename) as fd:
		for line in fd:
			line = line.strip()
			first = int(line[:line.find('-')])
			others = [int(i) for i in line[line.find('-') + 1:].split(",")]
			if first not in grid:
				grid[first] = set()
			for i in others:
				grid[first].add(i)
				if i not in grid:
					grid[i] = set()
				grid[i].add(first)

	d1 = distance(1, grid, 2026)
	d2 = distance(2, grid, 2026)
	d3 = distance(3, grid, 2026)
	p_1 = [47, 30]
	p_2 = [29, 59]
	p_3 = [56, 35]
	u_1 = [p_1[0] + p_1[1], p_1[0] - p_1[1]]
	u_2 = [p_2[0] + p_2[1], p_2[0] - p_2[1]]
	u_3 = [p_3[0] + p_3[1], p_3[0] - p_3[1]]

	u_min = -100000000
	u_max = 100000000
	v_min = -100000000
	v_max = 100000000

	for x, y, di in ((u_1[0], u_1[1], d1), (u_2[0], u_2[1], d2), (u_3[0], u_3[1], d3)):
		u_min = max(u_min, x - di)
		u_max = min(u_max, x + di)
		v_min = max(v_min, y - di)
		v_max = min(v_max, y + di)

	possible = []

	for x in range(u_min, u_max + 1):
		for y in range(v_min, v_max + 1):
			if (x + y) % 2 == 0 and max(abs(u_1[0] - x), abs(u_1[1] - y)) == d1 and max(abs(u_2[0] - x), abs(u_2[1] - y)) == d2 and max(abs(u_3[0] - x), abs(u_3[1] - y)) == d3:
				possible.append(f"{(x + y) // 2},{(x - y) // 2}")

	return possible

	


if __name__ == "__main__":
	start = time()
	result = p1("input.txt")
	end = time()
	print(f"Part 1, Result: {result}, Time: {(end - start) * 1000}ms")
	start = time()
	result = p2("input.txt")
	end = time()
	print(f"Part 2, Result: one of {result}, Ig there is a way to check which it is, but I am too lazy, I can check 2 by hand, Time: {(end - start) * 1000}ms")
