#include <ctype.h>

#include "../include/string_t.h"
#include "../include/lexer.h"
#include "../include/Common.h"

typedef struct {
	const char* str;
	int len;
	TokenKind kind;
} Keyword;

static Keyword kwds[] = {
	{"program", 7, PROGRAM},
};

#define KEYWORDS_COUNT (sizeof(kwds) / sizeof(kwds[0]))

static char* TokenNames[] = {
	[PROGRAM] = "program",
	[PLUS] = "+",
	[INTLIT] = "integer lit",
	[TEOF] = "EOF",
};

void InitLexer(Lexer* lx, String* src, char* f) {
	lx->src = src;
	lx->filename = f;
	lx->curr_char = 0;
	lx->pos = 0;
	lx->line = 1;
	lx->column = 1;
}

void PrintToken(Token* tok) {
	printf("(%s| %s:%d:%d)\n", TokenNames[tok->kind], tok->loc.file, tok->loc.line, tok->loc.column);
}

Loc LexerGetLoc(Lexer* lx) {
	return (Loc){.file = lx->filename, .line = lx->line, .column = lx->column};
}

void LexerAdvance(Lexer* lx) {
	if (lx->curr_char == '\n') {
		lx->line++;
		lx->column = 1;
	} else {
		lx->column++;
	}

	lx->pos++;
	lx->curr_char = (lx->pos < lx->src->count)
					? lx->src->items[lx->pos]
					: EOF;
}

void LexerSkipWhiteSpace(Lexer* lx) {
	while (isspace(lx->curr_char)) {
		LexerAdvance(lx);
	}
}

TokenKind LookupKeywords(String* buf) {
	for (int i = 0; i < KEYWORDS_COUNT; i++) {
		if (buf->count != kwds[i].len) continue;
		if (StringIsEqualToCstr(buf, kwds[i].str)) return kwds[i].kind;
	}

	return IDENT;
}

Token LexerScanIdOrKeyword(Lexer* lx) {
	Loc loc = LexerGetLoc(lx);
	String buf = {0};

	while (isalnum(lx->curr_char)) {
		StringAppend(&buf, lx->curr_char);
		LexerAdvance(lx);
	}

	TokenKind kind = LookupKeywords(&buf);
	if (kind == IDENT) {
		return (Token) {
			.kind = IDENT,
			.name = StringToCstr(&buf)
		};
	}

	return (Token) {
		.kind = kind,
		.loc = loc
	};
}

Token LexerGetToken(Lexer* lx) {
	Loc loc = LexerGetLoc(lx);
	if (lx->curr_char == EOF) return (Token){.kind = TEOF, .loc = loc};
	LexerSkipWhiteSpace(lx);
	// LexerSkipComments(lx);
	
	// if (IsString(lx)) {
	// 	// string scan
	// }

	// if (IsDigit(lx)) {
	// 	// do the number scan
	// }

	if (isalpha(lx->curr_char)) {
		return LexerScanIdOrKeyword(lx);
	}

	// if (IsOperator(lx)) {
	// 	// scan operator
	// }

	printf("%c", lx->curr_char);
	LexerAdvance(lx);
	return (Token){.kind = PLUS, .loc = loc};
	// fatal error, unrecognized token
}
