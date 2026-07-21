#include "../include/String.h"
#include "../include/Common.h"
#include "../include/Arona.h"
#include <string.h>
#include <stdlib.h>


bool StringAppend(String* str, char c) {
	if (str->capacity <= str->count) {
		if (str->capacity == 0) str->capacity = 256;
		else str->capacity *= 2;
		str->items = (char*)realloc(str->items, str->capacity * sizeof(char));
		if (str->items == NULL) return false;
	}
	
	str->items[str->count] = c;
	str->count++;
	return true;
}

bool CstrToString(String* s, const char* cstr) {
	for (size_t i = 0; i < strlen(cstr); ++i) {
		if (!StringAppend(s, cstr[i])) return false;
	}
	return true;
}

bool ReadFileToString(String* s, FILE* f) {
	if (f == NULL || s == NULL) return false;

	char c;
	while ((c = fgetc(f)) != EOF) {
		if (!StringAppend(s, c)) return false;
	}
	return true;
}

bool StringIsEqualToCstr(String* s, const char* cstr) {
	if (s->count != strlen(cstr)) return false;

	for (int i = 0; i < s->count; i++) {
		if (s->items[i] != cstr[i]) return false;
	}

	return true;
}

char* StringToCstr(String* buf, Arona* arona) {
	// char* out = AronaPushArray(arona, char*, buf->count+1)
	char* out = AronaPush(arona, buf->count+1, false);
    // char* out = malloc(buf->count + 1);
    memcpy(out, buf->items, buf->count);
    out[buf->count] = '\0';
    return out;
}
