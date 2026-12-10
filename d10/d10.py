from time import time
from struct import parsing


def do1maze(maze):
	total = 0
	for i in range(len(maze.starts)):
		total += maze.find(i)
	return total


def p1(filename):
	mazes = parsing(filename)

	total = 1
	for maze in mazes:
		total *= do1maze(maze)
	return total


def do1(maze):
	return maze.find_simultaneous()
	

def p2(filename):
	mazes = parsing(filename)

	total = 1
	for maze in mazes:
		total *= do1(maze)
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