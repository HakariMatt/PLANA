#include "../include/Arena.h"

Arena* ArenaCreate(u64 capacity) {
	Arena* arena = (Arena*)malloc(capacity);
	arena->capacity = capacity;
	arena->pos = ARENA_BASE_POS;
	return arena;
}

void ArenaDestroy(Arena* arena) {

}

void* ArenaPush(Arena* arena, u64 size) {

}

void ArenaPop(Arena* arena, u64 size) {

}

void ArenaPopTo(Arena* arena, u64 pos) {

}

void ArenaClear(Arena* arena) {

}
