// gcc -no-pie -Wno-stack-protector -z execstack -Wl,-z,norelro -o vuln vuln.c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main() {
  setvbuf(stdout, NULL, _IONBF, 0);
  setvbuf(stdin, NULL, _IONBF, 0);

  printf("a sh? ill never give you a sh. who even gives a sh?\n");

  gid_t gid = getegid();
  setresgid(gid, gid, gid);

  char not_a_sh[105];
  scanf("%100s", not_a_sh);
  ((void (*)())not_a_sh)();

  return 0;
}