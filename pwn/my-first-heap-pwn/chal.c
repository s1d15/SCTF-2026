// gcc -o chal chal.c -fno-stack-protector -no-pie -Wl,-z,relro -Wl,-z,lazy
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

#define CHUNK_SIZE 0x30

char* chunks[8] = {0};

void win() {
    execve("/bin/sh", 0, 0);
}

int main() {
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);
    int choice = 0;
    int idx = 0;
    while (1) {
        printf("> ");
        scanf("%d", &choice);
        switch (choice) {
            case 1:
                printf("> ");
                scanf("%d", &idx);
                if (idx < 0 || idx >= 8) break;
                chunks[idx] = malloc(CHUNK_SIZE);
                puts("ok");
                break;
            case 2:
                printf("> ");
                scanf("%d", &idx);
                if (idx < 0 || idx >= 8 || chunks[idx] == NULL) break;
                free(chunks[idx]);
                puts("ok");
                break;
            case 3:
                printf("> ");
                scanf("%d", &idx);
                if (idx < 0 || idx >= 8 || chunks[idx] == NULL) break;
                printf("> ");
                getchar();
                read(0, chunks[idx], 0x80);
                puts("ok");
                break;
            case 0:
            default:
                puts("bye");
                exit(0);
        }
    }
}
