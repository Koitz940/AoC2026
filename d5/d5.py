from time import time

APPEND = 0
MULT = 1
DIV = 2
REPLACE = 3
OCT = 4
BKSP = 5

def parse(input):
	thingies = [a[1:-1] for a in input.split()]
	al = []
	for button in thingies:
		if button[0] in "0123456789":
			sep = button.split("->")
			if len(sep) == 2:
				al.append((REPLACE, int(sep[0]), int(sep[1])))
			else:
				al.append((APPEND, int(sep[0])))

		else:
			match button[0]:
				case '*':
					al.append((MULT, int(button[1:])))
				case '/':
					al.append((DIV, int(button[1:])))
				case 'o':
					al.append((OCT,))
				case 'b':
					al.append((BKSP,))

	return al

def press(button, cur):
	match button[0]:
		case 0:
			return cur * 10 + button[1]
		
		case 1:
			return cur * button[1]

		case 2:
			return cur // button[1]

		case 3:
			return int(str(cur).replace(str(button[1]), str(button[2])))

		case 4:
			return int(oct(cur)[2:])

		case 5:
			return cur // 10


def combinations(buttons, i, n, curs, seen):
	total = 0

	if i == n:
		return 0

	new = []
	for cur in curs:
		for button in buttons:
			candidate = press(button, cur)
			if candidate in seen:
				continue
			seen.add(candidate)
			new.append(candidate)
			total += candidate
	if len(new) == 0:
		return total
	
	return total + combinations(buttons, i + 1, n, new, seen)

def combinations2(buttons, curs, seen):
	total = 0

	new = []
	for cur in curs:
		for button in buttons:
			candidate = press(button, cur)
			if candidate >= 10000 or candidate in seen:
				continue
			seen.add(candidate)
			new.append(candidate)
			total += candidate

	if len(new) == 0:
		return total
	
	return total + combinations2(buttons, new, seen)

def p1(filename):
	with open(filename) as fd:
		al = parse(fd.read().strip())

	return combinations(al, 0, 3, [0], set())


def p2(filename):
	with open(filename) as fd:
		al = parse(fd.read().strip())

	s = set()
	ret = combinations2(al, [0], s)
	return ret

if __name__ == "__main__":
	start = time()
	result = p1("input.txt")
	end = time()
	print(f"Part 1, Result: {result}, Time: {(end - start) * 1000}ms")
	start = time()
	result = p2("input.txt")
	end = time()
	print(f"Part 2, Result: {result}, Time: {(end - start) * 1000}ms")