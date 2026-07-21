#ifndef _LEXER_H
#define _LEXER_H

#include "../include/String.h"
#include "../include/Arona.h"

typedef enum {
	PROGRAM,
	PRINT,
	INTLIT,
	STRING_LIT,
	PLUS,
	IDENT,
	SQB_L,
	SQB_R,

	NONE,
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
		char* value;
	};
	Loc loc;
} Token;

typedef struct {
	Arona* arona;
	String* src;
	char* filename;
	int curr_char;
	int pos;
	int line;
	int column;
} Lexer;

void InitLexer(Arona* arona, Lexer* lx, String* src, char* f);
Token LexerGetToken(Lexer* lx);

void PrintToken(Token* tok);

#endif