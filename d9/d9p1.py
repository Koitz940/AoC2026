def parsing(filename):
	with open(filename) as fd:
		lines = fd.readlines()
		lines = [i.strip() for i in lines]

	grid = [['#' for _ in range(len(lines[0]) + 4)]]
	grid.append(['#' for _ in range(len(lines[0]) + 4)])
	for line in lines:
		new = ['#', "#"]
		for i in line:
			new.append(i)
		new.append('#')
		new.append('#')
		grid.append(new.copy())
	grid.append(['#' for _ in range(len(lines[0]) + 4)])
	grid.append(['#' for _ in range(len(lines[0]) + 4)])

	return grid

def accept_down(c):
	return c in "|7F"

def accept_up(c):
	return c in "|LJ"

def accept_left(c):
	return c in "-J7"

def accept_right(c):
	return c in "-FL"

def accept_down_ordot(c):
	return c in "|7F."

def accept_up_ordot(c):
	return c in "|LJ."

def accept_left_ordot(c):
	return c in "-J7."

def accept_right_ordot(c):
	return c in "-FL."

def apply(grid, num, i, j):
	match num:
		case 12:
			grid[i][j] = '-'
			return True
		case 10:
			grid[i][j] = '7'
			return True
		case 9:
			grid[i][j] = 'J'
			return True
		case 6:
			grid[i][j] = 'F'
			return True
		case 5:
			grid[i][j] = 'L'
			return True
		case 3:
			grid[i][j] = '|'
			return True

	return False

def checkfirst(grid, i, j):
	num = 1 if accept_right(grid[i][j - 1]) else 0
	num = (num << 1) + (1 if accept_left(grid[i][j + 1]) else 0)
	num = (num << 1) + (1 if accept_up(grid[i + 1][j]) else 0)
	num = (num << 1) + (1 if accept_down(grid[i - 1][j]) else 0)

	return apply(grid, num, i, j)

def checksecond(grid, i, j):
	num = 1 if accept_right_ordot(grid[i][j - 1]) else 0
	num = (num << 1) + (1 if accept_left_ordot(grid[i][j + 1]) else 0)
	num = (num << 1) + (1 if accept_up_ordot(grid[i + 1][j]) else 0)
	num = (num << 1) + (1 if accept_down_ordot(grid[i - 1][j]) else 0)

	return apply(grid, num, i, j)

def update(grid, n, m):
	changed = False

	for i in range(2, n):
		for j in range(2, m):
			if not grid[i][j] == '.':
				continue
			maybe = checkfirst(grid, i, j)
			changed = maybe or changed
			if maybe:
				continue
			maybe = checksecond(grid, i, j)
			changed = maybe or changed

	return changed

def base(c):
	match c:
		case '|':
			return 2
		case '-':
			return 3
		case 'F':
			return 5
		case '7':
			return 7
		case 'L':
			return 11
		case 'J':
			return 13

def p1(filename):
	grid = parsing(filename)
	n = len(grid) - 2
	m = len(grid[0]) - 2

	changed = True
	while changed:
		changed = update(grid, n, m)
	total = 0
	for i in range(2, n):
		for j in range(2, m):
			total += 0 if grid[i][j] == '.' or grid[i][j] == "#" else base(grid[i][j]) * (i - 1 + (j - 2) * 1000)

	return total
