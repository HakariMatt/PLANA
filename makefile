CC = gcc
CFLAGS =
TARGET = plana
SOURCES = 	src/Lexer.c \
			src/Arona.c \
			src/String.c \
			src/main.c 

all:
	$(CC) $(CFLAGS) $(SOURCES) -o $(TARGET)

clean:
	rm $(TARGET)