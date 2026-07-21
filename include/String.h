#ifndef __STRING_T
#define __STRING_T

#include <stdbool.h>
#include <stdlib.h>
#include <stdio.h>

#include "Arona.h"

#define StrFmt "%.*s"
#define StrArg(s) (s).count, (s).items

typedef struct {
	char* items;
	int count;
	int capacity;
} String;

bool StringAppend(String*, char);
bool CstrToString(String*, const char*);
bool ReadFileToString(String*, FILE*);
bool StringIsEqualToCstr(String*, const char*);
char* StringToCstr(String* buf, Arona* arona);

#endif