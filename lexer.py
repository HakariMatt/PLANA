from enum import Enum


class T(Enum):
	PRINT   = "print"
	DUP     = "dup"
	SWAP    = "swap"
	OVER    = "over"
	DROP    = "drop"
	OOVER   = "oover"
	IF      = "if"
	ELSE    = "else"
	PROGRAM = "program"
	WHILE   = "while"
	LOCALS  = "locals"
	CODE	= "code"

	STACK   = "stack"

	PLUS    = "+"
	MINUS   = "-"
	STAR    = "*"
	SLASH   = "/"
	SLASHSLASH = "//"
	PERCENT = "%"

	LT		= "<"
	GT      = ">"
	LTEQ    = "<="
	GTEQ    = ">="
	EQEQ    = "=="
	NOTEQ   = "!="
	
	EQ      = "="

	L_BRACE = "{"
	R_BRACE = "}"
	L_PAREN = "("
	R_PAREN = ")"
	

	LITERAL = "literal"
	IDENT	= "ident"

	NONE    = "none"
	EOF     = "EOF"

	def __repr__(self):
		return f"{self.value}"


class Token:
	def __init__(self, kind: T, value):
		self.kind: T = kind
		self.value = value
	
	def __repr__(self):
		return f"{self.kind.name}({self.value})"
		

class Lexer:
	def __init__(self, src: str):
		self.src = src
		self.curr_char = self.src[0]
		self.pos = 0

		self.keywords = {
			"print": T.PRINT,
			"dup"  : T.DUP,
			"swap" : T.SWAP,
			"over" : T.OVER,
			"oover": T.OOVER,
			"drop" : T.DROP,
			"if"   : T.IF,
			"else" : T.ELSE,
			"program" : T.PROGRAM,
			"while": T.WHILE,
			"stack": T.STACK,
			"locals": T.LOCALS,
			"code" : T.CODE,
		}

		self.operators = {
			"+": T.PLUS,
			"-": T.MINUS,
			"*": T.STAR,
			"/": T.SLASH,
			"//": T.SLASHSLASH,
			"%": T.PERCENT,
			"==": T.EQEQ,
			"!=": T.NOTEQ,
			"<": T.LT,
			">": T.GT,
			"<=": T.LTEQ,
			">=": T.GTEQ,
			
			"=": T.NONE,
			"!": T.NONE,
			
			"{": T.L_BRACE,
			"}": T.R_BRACE,
			"(": T.L_PAREN,
			")": T.R_PAREN,
		}
	
	def scan_operator(self):
		op = self.curr_char
		
		if op == '=':
			if self.peek() == '=':
				self.advance()
				self.advance()
				return Token(T.EQEQ, '==')
		
		if op == '<':
			if self.peek() == '=':
				self.advance()
				self.advance()
				return Token(T.LTEQ, '<=')
			else:
				self.advance()
				return Token(T.LT, '<')
		
		if op == '>':
			if self.peek() == '=':
				self.advance()
				self.advance()
				return Token(T.LTEQ, '>=')
			else:
				self.advance()
				return Token(T.GT, '>')
		
		if op == '!':
			if self.peek() == '=':
				self.advance()
				self.advance()
				return Token(T.NOTEQ, '!=')
		
		op = self.curr_char
		self.advance()
		if op in self.operators:
			return Token(self.operators[op], op)
		return Token(T.NONE, "")
	
	def scan_id_or_kwd(self):
		buf = ""
		while self.is_alpha() or self.is_digit():
			buf += self.curr_char
			self.advance()

		if buf in self.keywords:
			return Token(self.keywords[buf], buf)
	
		return Token(T.IDENT, buf)
	
	def scan_number(self):
		buf = ""

		while self.is_digit():
			buf += self.curr_char
			self.advance()

		return Token(T.LITERAL, int(buf))

	def is_operator(self):
		if self.curr_char is None:
			return False

		if self.curr_char in self.operators:
			return True

	def is_alpha(self):
		if self.curr_char is None:
			return False

		if ord('A') <= ord(self.curr_char) <= ord('Z') or \
		   ord('a') <= ord(self.curr_char) <= ord('z') or self.curr_char == '_':
			return True
		return False

	def is_digit(self):
		return self.curr_char in "0123456789"

	def at_end(self):
		return self.curr_char is None

	def advance(self):
		self.pos += 1
		if self.pos < len(self.src):
			self.curr_char = self.src[self.pos]
		else:
			self.curr_char = None

	def peek(self):
		if self.pos >= len(self.src):
			return None
		return self.src[self.pos+1]

	
	def is_ws(self):
		return self.curr_char in (" ", "\t", "\n")

	def skip_ws_and_comments(self):
		while True:
			while self.is_ws():
				self.advance()

			break

		# TODO: add comments
		
	def scan_string(self):
		quote = self.curr_char
		self.advance()  # consume opening quote
		chars = []
		while self.curr_char is not None and self.curr_char != quote:
			if self.curr_char == '\\':
				self.advance()
				esc = self.curr_char
				mapping = {'n': '\n', 't': '\t', 'r': '\r', '\\': '\\', '"': '"', "'": "'", '0': '\0'}
				chars.append(mapping.get(esc, esc))
				self.advance()
			else:
				chars.append(self.curr_char)
				self.advance()

		if self.curr_char == quote:
			self.advance()  # consume closing quote
		else:
			print("unterminated string literal")

		return Token(T.LITERAL, ''.join(chars))
	
	def is_string_start(self):
		return self.curr_char == '"'
	
	def get_token(self) -> Token:
		self.skip_ws_and_comments()

		if self.at_end():
			return Token(T.EOF, "")
			
		if self.is_string_start():
			return self.scan_string()

		if self.is_digit():
			return self.scan_number()

		if self.is_alpha():
			return self.scan_id_or_kwd()

		if self.is_operator():
			return self.scan_operator()

		self.advance()

		return Token(T.NONE, f"{self.curr_char}")

	def lex_all(self):
		tokens = []
		tok = self.get_token()        
		while tok.kind != T.EOF:
			tokens.append(tok)
			tok = self.get_token()
		return tokens
