from d9p1 import parsing, base, accept_up, accept_right, accept_left, accept_down, accept_down_ordot, accept_left_ordot, accept_right_ordot, accept_up_ordot
from DSU import DSU

directions = tuple(((0,1), (1,0), (-1,0), (0,-1)))


class thing:
	def __init__(self, grid):
		self.grid = grid
		self.n = len(grid) - 2
		self.m = len(grid[0]) - 2
		self.sets = generate_sets(grid, self.n, self.m)


def apply(data, num, i, j):
	match num:
		case 12:
			data.grid[i][j] = '-'
			data.sets.add((i, j))
			if data.grid[i][j + 1] not in ".#":
				data.sets.union((i, j), (i, j + 1))
			if data.grid[i][j - 1] not in ".#":
				data.sets.union((i, j), (i, j - 1))
			return True
		case 10:
			data.grid[i][j] = '7'
			data.sets.add((i, j))
			if data.grid[i + 1][j] not in ".#":
				data.sets.union((i, j), (i + 1, j))
			if data.grid[i][j - 1] not in ".#":
				data.sets.union((i, j), (i, j - 1))
			return True
		case 9:
			data.grid[i][j] = 'J'
			data.sets.add((i, j))
			if data.grid[i - 1][j] not in ".#":
				data.sets.union((i, j), (i - 1, j))
			if data.grid[i][j - 1] not in ".#":
				data.sets.union((i, j), (i, j - 1))
			return True
		case 6:
			data.grid[i][j] = 'F'
			data.sets.add((i, j))
			if data.grid[i][j + 1] not in ".#":
				data.sets.union((i, j), (i, j + 1))
			if data.grid[i + 1][j] not in ".#":
				data.sets.union((i, j), (i + 1, j))
			return True
		case 5:
			data.grid[i][j] = 'L'
			data.sets.add((i, j))
			if data.grid[i][j + 1] not in ".#":
				data.sets.union((i, j), (i, j + 1))
			if data.grid[i - 1][j] not in ".#":
				data.sets.union((i, j), (i - 1, j))
			return True
		case 3:
			data.grid[i][j] = '|'
			data.sets.add((i, j))
			if data.grid[i + 1][j] not in ".#":
				data.sets.union((i, j), (i + 1, j))
			if data.grid[i - 1][j] not in ".#":
				data.sets.union((i, j), (i - 1, j))
			return True

	return False

def checkfirst(data, i, j):
	num = 1 if accept_right(data.grid[i][j - 1]) else 0
	num = (num << 1) + (1 if accept_left(data.grid[i][j + 1]) else 0)
	num = (num << 1) + (1 if accept_up(data.grid[i + 1][j]) else 0)
	num = (num << 1) + (1 if accept_down(data.grid[i - 1][j]) else 0)

	return apply(data, num, i, j)

def checksecond(data, i, j):
	num = 1 if accept_right_ordot(data.grid[i][j - 1]) else 0
	num = (num << 1) + (1 if accept_left_ordot(data.grid[i][j + 1]) else 0)
	num = (num << 1) + (1 if accept_up_ordot(data.grid[i + 1][j]) else 0)
	num = (num << 1) + (1 if accept_down_ordot(data.grid[i - 1][j]) else 0)

	return apply(data, num, i, j)


def checkside(data, i, j, d, dir):
	k = i + d[0]
	q = j + d[1]
	if not data.grid[k][q] == '.':
		return False

	if d != (0, 1):
		if accept_right(data.grid[k][q - 1]) and data.sets.find((k, q - 1)) == data.sets.find((i + dir[0], j + dir[1])):
			return False

	if d != (0, -1):
		if accept_left(data.grid[k][q + 1]) and data.sets.find((k, q + 1)) == data.sets.find((i + dir[0], j + dir[1])):
			return False

	if d != (1, 0):
		if accept_down(data.grid[k - 1][q]) and data.sets.find((k - 1, q)) == data.sets.find((i + dir[0], j + dir[1])):
			return False

	if d != (-1, 0):
		if accept_up(data.grid[k + 1][q]) and data.sets.find((k + 1, q)) == data.sets.find((i + dir[0], j + dir[1])):
			return False

	return True


def choosenum(dir, d):
	match dir:
		case (1,0):
			match d:
				case (1, 0):
					return 3
				case (0, 1):
					return 5
				case (0, -1):
					return 9
		case (-1, 0):
			match d:
				case (-1, 0):
					return 3
				case (0, 1):
					return 6
				case (0, -1):
					return 10
		case (0, 1):
			match d:
				case (1, 0):
					return 10
				case (0, 1):
					return 12
				case (-1, 0):
					return 9
		case (0, -1):
			match d:
				case (1, 0):
					return 6
				case (0, -1):
					return 12
				case (-1, 0):
					return 5


def checkthird(data, i, j):
	num = None
	amount = 0
	if accept_up(data.grid[i + 1][j]):
		for d in directions:
			if d == (1, 0):
				continue
			if checkside(data, i, j, d, (1, 0)):
				amount += 1
				num = choosenum((-1, 0), d)

	elif accept_down(data.grid[i - 1][j]):
		for d in directions:
			if d == (-1, 0):
				continue
			if checkside(data, i, j, d, (-1, 0)):
				amount += 1
				num = choosenum((1, 0), d)

	elif accept_right(data.grid[i][j - 1]):
		for d in directions:
			if d == (0, -1):
				continue
			if checkside(data, i, j, d, (0, -1)):
				amount += 1
				num = choosenum((0, 1), d) 

	elif accept_left(data.grid[i][j + 1]):
		for d in directions:
			if d == (0, 1):
				continue
			if checkside(data, i, j, d, (0, 1)):
				amount += 1
				num = choosenum((0, -1), d) 

	if amount == 1:
		return apply(data, num, i, j)

	return False
	


def update(data):
	changed = False

	for i in range(2, data.n):
		for j in range(2, data.m):
			if not data.grid[i][j] == '.':
				continue
			
			maybe = checkfirst(data, i, j)
			changed = maybe or changed
			if maybe:
				continue

			maybe = checksecond(data, i, j)
			changed = maybe or changed
			if maybe:
				continue

			maybe = checkthird(data, i, j)
			changed = maybe or changed

	return changed


def getdir(c):
	match c:
		case '|':
			return ((1, 0), (-1, 0))
		case '-':
			return ((0, 1), (0, -1))
		case 'J':
			return ((-1, 0), (0, -1))
		case 'L':
			return ((0, 1), (-1, 0))
		case '7':
			return ((1, 0), (0, -1))
		case 'F':
			return ((1, 0), (0, 1))
	return None


def generate_set(grid, i, j, dsu):
	if (i, j) in dsu:
		return

	dsu.add((i, j))
	directions = getdir(grid[i][j])
	oi = i
	oj = j
	for dir in directions:
		cur = dir
		i = oi
		j = oj
		while grid[i + cur[0]][j + cur[1]] not in ".#" and (i + cur[0], j + cur[1]) not in dsu:
			dsu.union((i, j), (i + cur[0], j + cur[1]))
			i += cur[0]
			j += cur[1]
			posible = getdir(grid[i][j])
			if posible is None:
				break
			cur = posible[1] if cur[0] == -posible[0][0] and cur[1] == -posible[0][1] else posible[0]


def generate_sets(grid, n, m):
	dsu = DSU()
	for i in range(2, n):
		for j in range(2, m):
			if grid[i][j] == '.' or grid[i][j] == '#':
				continue
			generate_set(grid, i, j, dsu)

	return dsu


def p2(filename):
	grid = parsing(filename)
	n = len(grid) - 2
	m = len(grid[0]) - 2

	data = thing(grid)

	changed = True
	while changed:
		changed = update(data)

	total = 0
	for i in range(2, n):
		for j in range(2, m):
			total += 0 if data.grid[i][j] == '.' or data.grid[i][j] == "#" else base(data.grid[i][j]) * (i - 1 + (j - 2) * 1000)

	return total
