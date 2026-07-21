#ifndef _ARENA_H
#define _ARENA_H

#include "Common.h"

#define ARENA_BASE_POS (sizeof(Arena))
#define ARENA_ALIGN (sizeof(void*))

typedef struct
{
	u64 capacity;
	u64 pos;
} Arena;

Arena* ArenaCreate(u64 capacity);
void ArenaDestroy(Arena* arena);

void* ArenaPush(Arena* arena, u64 size);
void ArenaPop(Arena* arena, u64 size);
void ArenaPopTo(Arena* arena, u64 pos);
void ArenaClear(Arena* arena);

#endif // _ARENA_H