#include <stdio.h>

#include "../include/lexer.h"
#include "../include/string_t.h"

int main(int argc, char** argv) {
	if (argc < 2) return 1;

	FILE* file = fopen(argv[1], "r");
	if (!file) return 1;

	String content = {0};
	if (!ReadFileToString(&content, file)) return 1;

	fclose(file);

	Lexer lx = {0};
	InitLexer(&lx, &content, argv[1]);

	Token tok = {0};
	while ((tok = LexerGetToken(&lx)).kind != TEOF) {
		PrintToken(&tok);
	}

	return 0;
}
