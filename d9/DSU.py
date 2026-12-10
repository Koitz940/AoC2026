class DSU:
	def __init__(self):
		self.parent = dict()
		self.rank = dict()

	def find(self, x):
		if self.parent[x] != x:
			self.parent[x] = self.find(self.parent[x])
		return self.parent[x]

	def add(self, x):
		if x not in self.parent:
			self.rank[x] = 0
			self.parent[x] = x

	def union(self, x, y):
		self.add(x)
		self.add(y)
		r1 = self.find(x)
		r2 = self.find(y)
		if r1 == r2:
			return

		if self.rank[r1] > self.rank[r2]:
			self.parent[r2] = r1
		elif self.rank[r1] < self.rank[r2]:
			self.parent[r1] = r2
		else:
			self.parent[r2] = r1
			self.rank[r1] += 1

	def __len__(self):
		return len(self.rank)

	def __contains__(self, item):
		return item in self.parent

	def __iter__(self):
		return iter(self.parent)

	def group_amount(self):
		return sum(1 for p in self.parent if self.find(p) == p)