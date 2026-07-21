CC = gcc
CFLAGS =
TARGET = plana
SOURCES = 	src/lexer.c \
			src/string_t.c \
			src/main.c 

all:
	$(CC) $(CFLAGS) $(SOURCES) -o $(TARGET)

clean:
	rm $(TARGET)