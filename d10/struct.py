import heapq
directions = tuple(((0, 1), (1, 0), (-1, 0), (0, -1)))

class Maze:
	n: int
	m: int
	starts: tuple[tuple[int]]
	robots: int
	distances: list[list[int]]
	maze: list[list[str]] #char, not string, but, yeah, I know list[str] is the same thing but this is what I did first

	def __init__(self, maze):
		self.maze = maze
		self.n = len(maze) - 1
		self.m = len(maze[0]) - 1

		self.starts = []
		for i in range(1, self.n):
			for j in range(1, self.m):
				if self.maze[i][j] == '@':
					self.starts.append((i, j))

		self.robots = len(self.starts)

		self.distances = [[0 for _ in range(self.m + 1)] for _ in range(self.n + 1)]
		self.distance()

	def __getitem__(self, key):
		return self.maze[key]

	def distance(self):
		for i in range(self.n):
			for j in range(self.m):
				if self.maze[i][j] == 'S':
					self.fill(i, j)

	def fill(self, i, j):
		seen = set() 
		seen.add((i, j))
		curs = [(i, j)]

		while len(curs) > 0:
			options = []
			for curx, cury in curs:
				for dx, dy in directions:
					option = (curx + dx, cury + dy)
					if option in seen:
						continue
					elif self[option[0]][option[1]] == '#':
						self.distances[option[0]][option[1]] = 9999999999999999999999
						continue

					seen.add(option)
					options.append(option)
					self.distances[option[0]][option[1]] = self.distances[curx][cury] + 1
			curs = options

	def find(self, n):
		start = self.starts[n]
		states = [(self.distances[start[0]][start[1]], start)]
		g = {start: 0}

		while states:
			_, cur = heapq.heappop(states)
			if self[cur[0]][cur[1]] == 'S':
				return g[cur]

			for dx, dy in directions:
				nxt = (cur[0] + dx, cur[1] + dy)
				x, y = nxt
				if self[x][y] != '#':
					potential_g = g[cur] + 1
					if potential_g < g.get(nxt, 99999999999999999999999999):
						g[nxt] = potential_g
						heapq.heappush(states, (potential_g + self.distances[x][y], nxt))

		print("failed")
		return 99999999999999999999999999


	def find_simultaneous(self):
		starts = tuple(self.starts)
		states = [(max(self.distances[start[0]][start[1]] for start in starts), starts)]
		g = {starts: 0}
		a_lot = 99999999999999999999999999

		while states:
			_, curs = heapq.heappop(states)
			if all(self[x][y] == 'S' for x, y in curs):
				return g[curs]

			for dx, dy in directions:
				nxts = tuple((dx + cx, dy + cy) if self[dx + cx][dy + cy] != "#" else (cx, cy) for cx, cy in curs)
				potential_g = g[curs] + 1
				if potential_g < g.get(nxts, a_lot):
					g[nxts] = potential_g
					heapq.heappush(states, (potential_g + max(self.distances[nx][ny] for nx, ny in nxts), nxts))

		print("failed")
		return a_lot


def parsing(filename):
	with open(filename) as fd:
		mazes = fd.read().split("\n\n")

	mazes = [Maze(maze.split("\n")) for maze in mazes]
	return mazes

