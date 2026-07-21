#include "../include/Arona.h"
#include <stdlib.h>
#include <stdbool.h>
#include <string.h>

Arona* AronaCreate(u64 capacity) {
	Arona* arona = (Arona*)malloc(capacity);
	arona->capacity = capacity;
	arona->pos = ARONA_BASE_POS;
	return arona;
}

void AronaDestroy(Arona* arona) {
	free(arona);
}

void* AronaPush(Arona* arona, u64 size, bool non_zero) {
	u64 pos_aligned = ALIGN(arona->pos, ARONA_ALIGN);
	u64 new_pos = pos_aligned + size;

	if (new_pos > arona->capacity) return NULL;

	arona->pos = new_pos;

	u8* out = (u8*)arona + pos_aligned;

	if (!non_zero) {
		memset(out, 0, size);
	}
	return out;
}

void AronaPop(Arona* arona, u64 size) {
	size = MIN(size, arona->pos - ARONA_BASE_POS);
	arona->pos -= size;
}

void AronaPopTo(Arona* arona, u64 pos) {
	u64 size = pos < arona->pos ? arona->pos - pos : 0;
	AronaPop(arona, size);
}

void AronaClear(Arona* arona) {
	AronaPopTo(arona, ARONA_BASE_POS);
}
