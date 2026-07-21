from lexer import Lexer, T
from plana_ast import OP, ast_unit, ast_block, ast_program, ast_stmt, ast_if, ast_while, ast_binop, ast_unop, ast_stack_op
import sys
from diag import Diag

class Parser:
	def __init__(self, lx: Lexer, diag: Diag):
		self.lx = lx
		self.diag = diag
		self.curr_token = self.lx.get_token()
		self.binop_tokens = [
			T.PLUS, T.MINUS, T.STAR, T.SLASH,
			T.LT,   T.GT,    T.LTEQ, T.GTEQ,
			T.EQEQ, T.NOTEQ, T.PERCENT,
		]
		self.unop_tokens = [
			T.PRINT,
		]
		self.stack_tokens = [
			T.DUP, T.SWAP, T.OVER, T.DROP
		]

		self.ops = {
			T.PLUS: OP.ADD,
			T.MINUS: OP.SUB,
			T.SLASH: OP.DIV,
			T.SLASHSLASH: OP.FLOORDIV,
			T.STAR: OP.MUL,
			T.EQEQ: OP.EQ,
			T.NOTEQ: OP.NEQ,
			T.LT: OP.LT,
			T.GT: OP.GT,
			T.LTEQ: OP.LEQ,
			T.GTEQ: OP.GEQ,
			T.PRINT: OP.PRINT,
			T.DROP: OP.DROP,
			T.DUP: OP.DUP,
			T.OVER: OP.OVER,
			T.SWAP: OP.SWAP,
			T.PERCENT: OP.MOD,
		}
		
		self.program_stop = [T.R_BRACE, T.R_PAREN]
	
	def fatal(self, msg):
		self.diag.fatal(self.curr_token.loc, msg, length=len(self.curr_token.value))

	def at(self, kind):
		return self.curr_token.kind == kind

	def eat(self, kind):
		if self.curr_token.kind == kind:
			self.curr_token = self.lx.get_token()
		else:
			self.fatal(f"expected '{kind.value}' got '{self.curr_token.kind.value}'")
	
	def _parse_op(self):
		op = None

		if self.curr_token.kind in self.binop_tokens:
			op = self.ops[self.curr_token.kind]
			self.eat(self.curr_token.kind)
			return ast_binop(op)
		if self.curr_token.kind in self.unop_tokens:
			op = self.ops[self.curr_token.kind]
			self.eat(self.curr_token.kind)
			return ast_unop(op)
		if self.curr_token.kind in self.stack_tokens:
			op = self.ops[self.curr_token.kind]
			self.eat(self.curr_token.kind)
			return ast_stack_op(op)
		if self.at(T.LITERAL):
			op = OP.PUSH
			val = self.curr_token.value
			self.eat(self.curr_token.kind)
			return ast_stack_op(op, val)

		self.fatal(f"unknown operator '{self.curr_token}'")
	
	def _parse_if(self):
		self.eat(T.IF)
		
		self.eat(T.L_PAREN)
		cond = self._parse_program()
		self.eat(T.R_PAREN)
		
		then_block = self._parse_block()
		if not self.at(T.ELSE):
			return ast_if(cond, then_block)
		
		self.eat(T.ELSE)
		if self.at(T.IF):
			else_block = self._parse_if()
		else:
			else_block = self._parse_block()
		return ast_if(cond, then_block, else_block)
		
	def _parse_while(self):
		self.eat(T.WHILE)
		
		self.eat(T.L_PAREN)
		cond = self._parse_program()
		self.eat(T.R_PAREN)
		
		loop_block = self._parse_block()
		
		return ast_while(cond, loop_block)
	
	def _parse_block(self):
		self.eat(T.L_BRACE)
		
		prgm = self._parse_program()
		
		self.eat(T.R_BRACE)
		return ast_block(prgm)
	
	def _parse_stmt(self):
		if self.at(T.IF):
			return self._parse_if()
		if self.at(T.WHILE):
			return self._parse_while()
		elif self.at(T.L_BRACE):
			return self._parse_block()
		else:
			return self._parse_op()

	def _parse_program(self):
		
		prgm = []
		while not self.curr_token.kind in self.program_stop:
			prgm.append(self._parse_stmt())
		
		return ast_program(prgm)

	def parse_file(self):
		if self.curr_token.kind != T.PROGRAM:
			print("expected program block ('program { ... }')")
			sys.exit(1)
		self.eat(T.PROGRAM)
		return ast_unit(self._parse_block())

