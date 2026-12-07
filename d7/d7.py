from time import time
from z3 import *
import numpy as np

KNOWN = 0
MOVE = 1
BETWEEN = 2

def find(coordinates, target):
	match coordinates[target][0]:	
		case 1:
			x1, y1 = find(coordinates, coordinates[target][3])
			x1 += coordinates[target][1]
			y1 += coordinates[target][2]
			coordinates[target] = (KNOWN, x1, y1)

		case 2:
			x1, y1 = find(coordinates, coordinates[target][1])
			x2, y2 = find(coordinates, coordinates[target][2])
			coordinates[target] = (KNOWN, (x1 + x2) // 2, (y1 + y2) // 2)

		case _:
			pass

	return (coordinates[target][1], coordinates[target][2])
		

def p1(filename):
	coordinates = {}
	with open(filename) as fd:
		for line in fd:
			line = line.strip().split()

			match len(line):
				case 4:
					coordinates[line[0]] = (KNOWN, int(line[3][:line[3].find(",")]), int(line[3][line[3].find(",") + 1:]))

				case 5:
					coordinates[line[0]] = (MOVE, int(line[2][:line[2].find(",")]), int(line[2][line[2].find(",") + 1:]), line[4])

				case _:
					coordinates[line[0]] = (BETWEEN, line[3], line[5])

	coords = find(coordinates, "SHOVEL")
	return f"{coords[0]},{coords[1]}"

def p2(filename):
	variables = {}
	a = set()
	n = 0
	j = 0
	with open(filename) as fd:
		for line in fd:
			line = line.strip().split()

			match len(line):
				case 4:
					if not line[0] in a:
						a.add(line[0])
						variables[line[0]] = j
						j += 1

				case 5:
					if not line[0] in a:
						a.add(line[0])
						variables[line[0]] = j
						j += 1
					if not line[4] in a:
						a.add(line[4])
						variables[line[4]] = j
						j += 1

				case _:
					if not line[0] in a:
						a.add(line[0])
						variables[line[0]] = j
						j += 1
					if not line[3] in a:
						a.add(line[3])
						variables[line[3]] = j
						j += 1
					if not line[5] in a:
						a.add(line[5])
						variables[line[5]] = j
						j += 1
			n+=1

	A = np.zeros((n, len(a)))
	b1 = np.zeros(n)
	b2 = np.zeros(n)
	x = RealVector('x', len(a))

	i = 0
	with open(filename) as fd:
		for line in fd:
			line = line.strip().split()

			match len(line):
				case 4:
					A[i][variables[line[0]]] = 1
					b1[i] = int(line[3][:line[3].find(",")])
					b2[i] = int(line[3][line[3].find(",") + 1:])

				case 5:
					A[i][variables[line[0]]] = 1
					A[i][variables[line[4]]] = -1
					b1[i] = int(line[2][:line[2].find(",")])
					b2[i] = int(line[2][line[2].find(",") + 1:])

				case _:
					A[i][variables[line[0]]] = 2
					A[i][variables[line[3]]] = -1
					A[i][variables[line[5]]] = -1

			i+=1
			

	s = Solver()
	for i in range(n):
		row = A[i]
		nz = np.nonzero(row)[0]
		expr = sum(int(row[j]) * x[j] for j in nz)
		s.add(expr == b1[i])

	x1 = None
	if s.check() == sat:
		m = s.model()
		x1 = m[x[variables["X"]]]

	s = Solver()
	for i in range(n):
		row = A[i]
		nz = np.nonzero(row)[0]
		expr = sum(int(row[j]) * x[j] for j in nz)
		s.add(expr == b2[i])

	y1 = None
	if s.check() == sat:
		m = s.model()
		y1 = m[x[variables["X"]]]

	return f"{x1},{y1}"

def p2noz3(filename):
	variables = {}
	a = set()
	n = 0
	j = 0
	with open(filename) as fd:
		for line in fd:
			line = line.strip().split()

			match len(line):
				case 4:
					if not line[0] in a:
						a.add(line[0])
						variables[line[0]] = j
						j += 1

				case 5:
					if not line[0] in a:
						a.add(line[0])
						variables[line[0]] = j
						j += 1
					if not line[4] in a:
						a.add(line[4])
						variables[line[4]] = j
						j += 1

				case _:
					if not line[0] in a:
						a.add(line[0])
						variables[line[0]] = j
						j += 1
					if not line[3] in a:
						a.add(line[3])
						variables[line[3]] = j
						j += 1
					if not line[5] in a:
						a.add(line[5])
						variables[line[5]] = j
						j += 1
			n+=1

	A = np.zeros((n, len(a)))
	b1 = np.zeros(n)
	b2 = np.zeros(n)

	i = 0
	with open(filename) as fd:
		for line in fd:
			line = line.strip().split()

			match len(line):
				case 4:
					A[i][variables[line[0]]] = 1
					b1[i] = int(line[3][:line[3].find(",")])
					b2[i] = int(line[3][line[3].find(",") + 1:])

				case 5:
					A[i][variables[line[0]]] = 1
					A[i][variables[line[4]]] = -1
					b1[i] = int(line[2][:line[2].find(",")])
					b2[i] = int(line[2][line[2].find(",") + 1:])

				case _:
					A[i][variables[line[0]]] = 2
					A[i][variables[line[3]]] = -1
					A[i][variables[line[5]]] = -1

			i+=1

	pivot_row = 0
	nrow, ncol = A.shape

	for col in range(ncol):
		if pivot_row >= nrow:
			break

		swap_row = None
		for r in range(pivot_row, nrow):
			if A[r, col] != 0:
				swap_row = r
				break

		if swap_row is None:
			continue

		A[[pivot_row, swap_row]] = A[[swap_row, pivot_row]]
		b1[pivot_row], b1[swap_row] = b1[swap_row], b1[pivot_row]
		b2[pivot_row], b2[swap_row] = b2[swap_row], b2[pivot_row]

		pivot_val = A[pivot_row, col]
		A[pivot_row] /= pivot_val
		b1[pivot_row] /= pivot_val
		b2[pivot_row] /= pivot_val

		for r in range(nrow):
			if r != pivot_row:
				factor = A[r, col]
				if factor != 0:
					b1[r] -= factor * b1[pivot_row]
					b2[r] -= factor * b2[pivot_row]
					A[r] -= factor * A[pivot_row]

		pivot_row += 1

	for row in range(nrow):
		if A[row][variables["X"]] != 0:
			return f"{int(b1[row]/A[row][variables["X"]])},{int(b2[row]/A[row][variables["X"]])}"
	



if __name__ == "__main__":
	start = time()
	result = p1("input.txt")
	end = time()
	print(f"Part 1, Result: {result}, Time: {(end - start) * 1000}ms")
	start = time()
	result = p2("input.txt")
	end = time()
	print(f"Part 2 (with Z3), Result: {result}, Time: {(end - start) * 1000}ms")
	start = time()
	result = p2noz3("input.txt")
	end = time()
	print(f"Part 2 (without Z3), Result: {result}, Time: {(end - start) * 1000}ms")