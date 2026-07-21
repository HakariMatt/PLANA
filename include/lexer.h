#ifndef _LEXER_H
#define _LEXER_H

#include "../include/string_t.h"

typedef enum {
	PROGRAM,
	INTLIT,
	PLUS,
	IDENT,

	TEOF
} TokenKind;

typedef struct {
	const char* file;
	int line;
	int column;
} Loc;

typedef struct {
	TokenKind kind;
	union {
		int integer;
		char* name;
	};
	Loc loc;
} Token;

typedef struct {
	String* src;
	char* filename;
	int curr_char;
	int pos;
	int line;
	int column;
} Lexer;

void InitLexer(Lexer* lx, String* src, char* f);
Token LexerGetToken(Lexer* lx);

void PrintToken(Token* tok);

#endif