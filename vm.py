import struct
from dataclasses import dataclass
from enum import Enum
import operator as ops

class OP(Enum):
	PUSH_CONST    = 0x00
	DUP           = 0x01
	DROP          = 0x02
	SWAP          = 0x03
	OVER          = 0x04
	PRINT         = 0x06
	ADD           = 0x07
	SUB           = 0x08
	MUL           = 0x09
	TRUEDIV       = 0x0A
	FLOORDIV      = 0x0B
	MOD           = 0x0C
	POWER         = 0x0D
	EQ            = 0x0E
	NEQ           = 0x0F
	LT            = 0x10
	GT            = 0x11
	LEQ           = 0x12
	GEQ           = 0x13
	IF_FALSE_JUMP = 0x17
	JUMP          = 0x18
	STOP          = 0x19

TYPES = {
	0: "i8",
	1: "u8",
	2: "i16",
	3: "u16",
	4: "i32",
	5: "u32",
	6: "i64",
	7: "u64",
	8: "str"
}

BINOPS = {
	OP.ADD:      ops.add,
	OP.SUB:      ops.sub,
	OP.MUL:      ops.mul,
	OP.TRUEDIV:  ops.truediv,
	OP.FLOORDIV: ops.floordiv,
	OP.MOD:      ops.mod,
	OP.POWER:    ops.pow,
	OP.EQ:       ops.eq,
	OP.NEQ:      ops.ne,
	OP.LT:       ops.lt,
	OP.GT:       ops.gt,
	OP.LEQ:      ops.le,
	OP.GEQ:      ops.ge,
}

@dataclass
class Const:
	ty: str
	value: int | float | str

	def __repr__(self):
		return f"{self.ty}: {self.value}"

class VirtualMachine:
	def __init__(self, bytecode: bytearray, version: tuple[int, int, int]):
		self.bytecode = bytecode
		self.stack = []
		self.pos = 0
		self.version = None
		self.const_pool_size = 0
		self.const_start = 0
		self.const_end = 0
		self.code_size = 0

		self.consts: list[Const] = []
		self.code = bytearray()

		self.stack = []
		self.pc = 0
	
	def _read_header(self) -> bool:
		magic = self.bytecode[self.pos:self.pos+5]; self.pos += 5
		if magic != b'PLANA':
			return False
		self.version = self.bytecode[self.pos:self.pos+3]; self.pos += 3
		self.const_pool_size = struct.unpack(">I", self.bytecode[self.pos:self.pos+4])[0]; self.pos += 4
		self.code_size = struct.unpack(">I", self.bytecode[self.pos:self.pos+4])[0]; self.pos += 4
		header_size = self.pos
		supposed_size = header_size + self.const_pool_size + self.code_size
		
		if len(self.bytecode) != supposed_size:
			return False
		
		return True
	
	def _read_const_pool(self):
		self.const_start = self.pos
		self.const_end = self.const_start + self.const_pool_size

		p = self.const_start
		while p < self.const_end:
			type_code = self.bytecode[p]; p += 1
			size = struct.unpack(">H", self.bytecode[p:p+2])[0]; p += 2
			raw = self.bytecode[p:p+size]; p += size
			ty = TYPES[type_code]
			value = None
			match ty:
				case 'str':
					value = raw.decode('utf-8')
				case ('i8' | 'i16' | 'i32' | 'i64'):
					value = int.from_bytes(raw, 'big', signed=True)
				case 'u8' | 'u16' | 'u32' | 'u64':
					value = int.from_bytes(raw, 'big', signed=False)
				case _:
					pass
			
			self.consts.append(Const(ty, value))
		
		if p != self.const_end:
			print(f"const pool parse mismatch")

	def _read_code(self):
		code_start = self.const_end
		code_end = code_start + self.code_size

		for p in range(code_start, code_end):
			self.code.append(self.bytecode[p])

	def _push(self, x):
		self.stack.append(x)
	
	def _pop(self):
		return self.stack.pop()
	
	def _unpack_short(self):
		return struct.unpack('>H', self.code[self.pc+1:self.pc+3])[0]

	def run(self):
		if not self._read_header():
			print("Error reading bytecode")
			return
		self._read_const_pool()
		self._read_code()
		
		# opcode = self.code[self.pc]
		while True:
			try:
				opcode = OP(self.code[self.pc])
			except:
				print(f"Unknown opcode {opcode.value:#04x} at PC={self.pc:#06x}")
				break

			match opcode:
				case OP.PUSH_CONST:
					# self.pc += 1
					const_idx = self._unpack_short()
					# print(f"PC={self.pc}, CONST_IDX={const_idx}")
					value = self.consts[const_idx].value
					self._push(value)
					self.pc += 3
				
				case OP.DUP:
					# TODO: check stack depth
					self._push(self.stack[-1])
					self.pc += 1
				
				case OP.DROP:
					# TODO: check stack depth
					self._pop()
					self.pc += 1
				
				case OP.SWAP:
					# TODO: check stack depth
					a = self._pop()
					b = self._pop()
					self._push(a)
					self._push(b)
					self.pc += 1
				
				case OP.OVER:
					# TODO: check stack depth
					self._push(self.stack[-2])
					self.pc += 1

				case OP.PRINT:
					# TODO: check stack depth
					a = self._pop()
					print(a, end='')
					self.pc += 1

				case OP.IF_FALSE_JUMP:
					# TODO: check stack depth
					a = self._pop()
					if not a:
						# self.pc += 1
						addr = self._unpack_short()
						# print(f"PC={self.pc}, ADDR={addr:#04x}")
						self.pc = addr
					else:
						self.pc += 3
				
				case OP.JUMP:
					# self.pc += 1
					addr = self._unpack_short()
					# print(f"PC={self.pc}, ADDR={addr:#04x}")
					self.pc = addr

				case OP.STOP:
					break
			
			if opcode in BINOPS:
				# TODO: check stack depth
				a = self._pop()
				b = self._pop()

				self._push(BINOPS[opcode](b, a))
				self.pc += 1
