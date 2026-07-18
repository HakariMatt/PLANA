import struct
from plana_ast import ast_unit, ast_block, ast_program, ast_if, ast_while, ast_binop, ast_unop, ast_stack_op, OP

class OPC:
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

BINOP_TO_OPC = {
    OP.ADD: OPC.ADD, OP.SUB: OPC.SUB, OP.MUL: OPC.MUL, OP.DIV: OPC.TRUEDIV, OP.FLOORDIV: OPC.FLOORDIV,
    OP.MOD: OPC.MOD, OP.EQ: OPC.EQ, OP.NEQ: OPC.NEQ, OP.LT: OPC.LT,
    OP.GT: OPC.GT, OP.LEQ: OPC.LEQ, OP.GEQ: OPC.GEQ,
}
STACKOP_TO_OPC = {
    OP.DUP: OPC.DUP, OP.DROP: OPC.DROP, OP.SWAP: OPC.SWAP, OP.OVER: OPC.OVER,
}

class Compiler:
    def __init__(self, unit: ast_unit, version):
        self.unit = unit
        self.version = version
        self.code = bytearray()
        self.const_pool = bytearray()
        self.consts = {}   # (type_tag, value) -> index, for dedup

    # ---- constant pool ----
    def _add_const(self, value):
        if isinstance(value, str):
            key = ("string", value)
            type_code = 0x08
            raw = value.encode("utf-8")
        else:
            key = ("i32", value)  # pick width later; i32 as a safe default for now
            type_code = 0x04
            raw = struct.pack(">i", value)

        if key in self.consts:
            return self.consts[key]

        idx = len(self.consts)
        self.const_pool += bytes([type_code])
        self.const_pool += struct.pack(">H", len(raw))
        self.const_pool += raw
        self.consts[key] = idx
        return idx

    # ---- code emission ----
    def _emit(self, opcode, operand=None):
        pos = len(self.code)
        self.code.append(opcode)
        if operand is not None:
            self.code += struct.pack(">H", operand)
        return pos

    def _patch_jump(self, pos):
        # pos points at the opcode byte; operand is the 2 bytes after it
        struct.pack_into(">H", self.code, pos + 1, len(self.code))

    def compile(self) -> bytearray:
        self._compile_block(self.unit.prgm)
        self._emit(OPC.STOP)
        return self.to_bytes()

    def _compile_block(self, block: ast_block):
        self._compile_program(block.prgm)

    def _compile_program(self, prgm: ast_program):
        for stmt in prgm.stmts:
            self._compile_stmt(stmt)

    def _compile_stmt(self, node):
        if isinstance(node, ast_if):
            self._compile_if(node)
        elif isinstance(node, ast_while):
            self._compile_while(node)
        elif isinstance(node, ast_block):
            self._compile_block(node)
        elif isinstance(node, ast_binop):
            self._emit(BINOP_TO_OPC[node.op])
        elif isinstance(node, ast_unop):
            self._emit(OPC.PRINT)
        elif isinstance(node, ast_stack_op):
            if node.op == OP.PUSH:
                idx = self._add_const(node.val)
                self._emit(OPC.PUSH_CONST, idx)
            else:
                self._emit(STACKOP_TO_OPC[node.op])
        else:
            raise ValueError(f"unhandled node {node}")

    def _compile_if(self, node: ast_if):
        self._compile_program(node.condition)
        jump_if_false = self._emit(OPC.IF_FALSE_JUMP, 0)  # placeholder
        self._compile_block(node.then_block)

        if node.else_block is None:
            self._patch_jump(jump_if_false)
            return

        jump_over_else = self._emit(OPC.JUMP, 0)
        self._patch_jump(jump_if_false)
        if isinstance(node.else_block, ast_if):
            self._compile_if(node.else_block)
        else:
            self._compile_block(node.else_block)
        self._patch_jump(jump_over_else)

    def _compile_while(self, node: ast_while):
        loop_start = len(self.code)
        self._compile_program(node.condition)
        jump_end = self._emit(OPC.IF_FALSE_JUMP, 0)
        self._compile_block(node.loop_block)
        self._emit(OPC.JUMP, loop_start)
        self._patch_jump(jump_end)

    def to_bytes(self) -> bytearray:
        header = bytearray()
        header += b"PLANA"
        header += bytes(self.version)
        header += struct.pack(">I", len(self.const_pool))
        header += struct.pack(">I", len(self.code))
        return header + self.const_pool + self.code