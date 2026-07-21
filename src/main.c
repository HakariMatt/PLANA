#include <stdio.h>

#include "../include/Lexer.h"
#include "../include/String.h"
#include "../include/Arona.h"

int main(int argc, char** argv) {
	if (argc < 2) return 1;

	FILE* file = fopen(argv[1], "r");
	if (!file) return 1;

	Arona* compile_arena = AronaCreate(MiB(10));

	String content = {0};
	if (!ReadFileToString(&content, file)) return 1;

	fclose(file);

	Lexer lx = {0};
	InitLexer(compile_arena, &lx, &content, argv[1]);

	Token tok = {0};
	while ((tok = LexerGetToken(&lx)).kind != TEOF) {
		PrintToken(&tok);
	}
	
	AronaDestroy(compile_arena);
	return 0;
}
