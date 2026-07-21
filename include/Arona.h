#ifndef _ARONA_H
#define _ARONA_H

/*
 *		Why ARONA and not ARENA? Because Plana can't live without Arona.
 */

#include <stdbool.h>
#include "Common.h"

#define ARONA_BASE_POS (sizeof(Arona))
#define ARONA_ALIGN (sizeof(void*))

#define AronaPushStruct(arona, T) (T*)AronaPush((arona), sizeof(T), false)
#define AronaPushStructNZ(arona, T) (T*)AronaPush((arona), sizeof(T), true)
#define AronaPushArray(arona, T, n) (T*)AronaPush((arona), sizeof(T) * (n), false)
#define AronaPushArrayNZ(arona, T, n) (T*)AronaPush((arona), sizeof(T) * (n), true)

typedef struct
{
	u64 capacity;
	u64 pos;
} Arona;

Arona* AronaCreate(u64 capacity);
void AronaDestroy(Arona* arona);

void* AronaPush(Arona* arona, u64 size, bool non_zero);
void AronaPop(Arona* arona, u64 size);
void AronaPopTo(Arona* arona, u64 pos);
void AronaClear(Arona* arona);

#endif // _ARONA_H