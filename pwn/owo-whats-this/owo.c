// gcc owo.c -fno-pie -no-pie -fno-stack-protector
#include <stdio.h>
#include <stdlib.h>

void owo_whats_this() {
  __asm__("pop %rdi; ret");
}

void owo_whats_thissssssssssssss(int sus) {
  if (sus == 67416741) {
    printf("sctf{fake_flag}");
  }
}

int main() {
  setbuf(stdin, NULL);
  setbuf(stdout, NULL);

  puts(":3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 :3 ");
  puts("pls input ur prompt :3");
  printf(">>> ");
  char* buf[16];
  gets(buf);
  puts("baii");
}
