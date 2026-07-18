import dis

def add():
	a = int(input("a> "))
	b = int(input("b> "))

	print(a + b)

dis.dis(add)
