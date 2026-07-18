from lexer import Lexer, T
from enum import Enum

class OP(Enum):
	ADD = "+"
	SUB = "-"
	DIV = "/"
	MUL = "*"
	MOD = "%"
	FLOORDIV = "//"

	EQ = "=="
	NEQ = "!="
	LT = "<"
	LEQ = "<="
	GT = ">"
	GEQ = ">="
	
	DUP = "dup"
	DROP = "drop"
	SWAP = "swap"
	OVER = "over"
	PUSH = "push"
	PRINT = "print"
		

class ast_unit:
	def __init__(self, prgm):
		self.prgm = prgm
		
	def __repr__(self):
		return f"unit( {self.prgm} )"

class ast_block:
	def __init__(self, prgm):
		self.prgm = prgm
		
	def __repr__(self):
		return f"block( {self.prgm} )"

class ast_program:
	def __init__(self, stmts):
		self.stmts = stmts
		
	def __repr__(self):
		return f"program( {self.stmts} )"

class ast_stmt:
	def __init__(self, stmt):
		self.stmt = stmt
		
	def __repr__(self):
		return f"stmt( {self.stmt} )"

class ast_if:
	def __init__(self, condition, then_block, else_block = None):
		self.condition = condition
		self.then_block = then_block
		self.else_block = else_block
	
	def __repr__(self):
		return f"if(cond: {self.condition} then: {self.then_block} else: {self.else_block} )"
	
class ast_while:
	def __init__(self, condition, loop_block):
		self.condition = condition
		self.loop_block = loop_block
	
	def __repr__(self):
		return f"while (cond: {self.condition}, loop: {self.loop_block})"

class ast_binop:
	def __init__(self, op):
		self.op = op
	
	def __repr__(self):
		return f"binop( {self.op.value} )"

class ast_unop:
	def __init__(self, op):
		self.op = op
	
	def __repr__(self):
		return f"unop( {self.op.value} )"

class ast_stack_op:
	def __init__(self, op, val=None):
		self.op = op
		self.val = val
	
	def __repr__(self):
		return f"stack_op( {self.op.value}{f', {self.val}' if self.val is not None else ''} )"


# unit = "program" program
# block = "{" program "}"
# program = [stmts]
# stmt = if | while | program | op
# if = "if" "(" program ")" block [ "else" block | if ]
# while = "while" condition program
# op = binop | unop | stack_op
# push = literal
# binop = + | - | * | / | == | < | > | <= | >= | !=
# unop = print
# stack_op = dup | swap | drop | over | push

