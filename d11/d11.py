from time import time

INF = 1 << 100

def parsing(filename):
	ops = []
	with open(filename) as fd:
		for line in fd:
			cur = [0 for _ in range(4)]
			line = line.split()
			cur[0] = 1 if line[3] == '+' else -1
			cur[1] = int(line[2] if line[3] == '-' else line[4])
			if len(line) > 5:
				cur[2] = 1 if line[7] == '>' else -1
				cur[3] = int(line[8])
			ops.append(cur.copy())
	return ops


def do1(op, cur):
	if (op[2] == 1 and not cur > op[3]) or (op[2] == -1 and not cur < op[3]):
		return cur

	return cur * op[0] + op[1]


def direct_image(ops, n):
	for op in ops:
		n = do1(op, n)
	return n


def p1(filename):
	ops = parsing(filename)

	return direct_image(ops, 2026)

	
def add(op, mn, mx):
	if op[0] == 1:
		return mn + op[1], mx + op[1]
	return op[1] - mx, op[1] - mn


def inverse_image(ops, target):
	n = len(ops)
	cache = {}

	def solve(i, mn, mx):
		answ = 0
		if (i, mn, mx) in cache:
			return cache[(i, mn, mx)]
		
		if mn > mx:
			cache[(i, mn, mx)] = 0
			return 0
		
		if i == n:
			answ = 1 if mn <= target <= mx else 0
			cache[(i, mn, mx)] = answ
			return answ

		k = ops[i][3]
		match ops[i][2]:
			case 0:
				answ = solve(i + 1, *add(ops[i], mn, mx))

			case 1:
				mn1, mx1 = add(ops[i], max(mn, k + 1), mx)
				answ = solve(i + 1, mn1, mx1) + solve(i + 1, mn, min(k, mx))

			case -1:
				mn1, mx1 = add(ops[i], mn, min(k - 1, mx))
				answ = solve(i + 1, mn1, mx1) + solve(i + 1, max(mn, k), mx)

		cache[(i, mn, mx)] = answ
		return answ

	return solve(0, -INF, INF)
	


def p2(filename):
	ops = parsing(filename)

	return inverse_image(ops, 2026)

if __name__ == "__main__":
	start = time()
	result = p1("input.txt")
	end = time()
	print(f"Part 1, Result: {result}, Time: {(end - start) * 1000}ms")
	start = time()
	result = p2("input.txt")
	end = time()
	print(f"Part 2, Result: {result}, Time: {(end - start) * 1000}ms")

""" for op in ops[::-1]:
	nxt = []
	if not op[2]:
		for i in range(len(valid)):
			nxt.append((valid[i] - op[1]) * op[0])
		valid = nxt
		continue
	for i in range(len(valid)):
		match op[2]:
			case 1:
				if not valid[i] > op[3]:
					nxt.append(valid[i])
			case -1:
				if not valid[i] < op[3]:
					nxt.append(valid[i])

		pos = (valid[i] - op[1]) * op[0]
		match op[2]:
			case 1:
				if pos > op[3]:
					nxt.append(pos)
			case -1:
				if pos < op[3]:
					nxt.append(pos)
	valid = nxt """