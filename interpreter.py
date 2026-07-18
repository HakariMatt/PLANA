from ssbl_ast import (
	ast_unit,
	ast_block,
	ast_program,
	ast_stmt,
	ast_if,
	ast_while,
	ast_binop,
	ast_unop,
	ast_stack_op,
	OP
)
import operator as ops

OP_TO_OPS = {
	OP.ADD: ops.add,
	OP.SUB: ops.sub,
	OP.DIV: ops.truediv,
	OP.MUL: ops.mul,
	OP.EQ: ops.eq,
	OP.NEQ: ops.ne,
	OP.LT: ops.lt,
	OP.LEQ: ops.le,
	OP.GT: ops.gt,
	OP.GEQ: ops.ge,
	OP.PRINT: print,
	OP.MOD: ops.mod,
}


class Interpreter:
	def __init__(self, unit: ast_unit):
		self.unit = unit
		self.stack = []
	
	def _pop(self):
		return self.stack.pop()
	
	def _push(self, x):
		self.stack.append(x)
	
	def _interpret_binop(self, binop):
		a = self._pop()
		b = self._pop()
		op = OP_TO_OPS[binop.op]
		self._push(op(b, a))
	
	def _interpret_unop(self, unop):
		op = OP_TO_OPS[unop.op]
		a = self._pop()
		_ = op(a)
	
	def _interpret_stack_op(self, stackop):
		op = stackop.op
		if op == OP.PUSH:
			self._push(stackop.val)
		
		if op == OP.DUP:
			self._push(self.stack[-1])
		
		if op == OP.SWAP:
			a = self._pop()
			b = self._pop()
			self._push(a)
			self._push(b)
		
		if op == OP.OVER:
			a = self.stack[-2]
			self._push(a)
			
		if op == OP.DROP:
			_ = self._pop()
	
	def _interpret_if(self, stmt):
		self._interpret_program(stmt.condition)
		
		c = self._pop()
		
		if c:
			self._interpret_program(stmt.then_block.prgm)
		else:
			if isinstance(stmt.else_block, ast_block):
				self._interpret_program(stmt.else_block.prgm)
			if isinstance(stmt.else_block, ast_if):
				self._interpret_if(stmt.else_block)
	
	def _interpret_while(self, stmt):
		while True:
			self._interpret_program(stmt.condition)
			c = self._pop()
			
			if c:
				self._interpret_program(stmt.loop_block.prgm)
			else:
				break
	
	def _interpret_program(self, prgm):
		for stmt in prgm.stmts:
			if isinstance(stmt, ast_stack_op):
				self._interpret_stack_op(stmt)
				
			if isinstance(stmt, ast_binop):
				self._interpret_binop(stmt)
			
			if isinstance(stmt, ast_unop):
				self._interpret_unop(stmt)
			
			if isinstance(stmt, ast_if):
				self._interpret_if(stmt)
				
			if isinstance(stmt, ast_while):
				self._interpret_while(stmt)
	
	def interpret(self):
		block = self.unit.prgm
		
		self._interpret_program(block.prgm)
		
