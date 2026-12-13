/* Library routines the Embench programs need that aren't provided in 
    sw/common/syscalls.c (already has memcpy, memset, strlen, strcmp). */
#include <stddef.h>

int memcmp (const void *a, const void *b, size_t n)
{
  const unsigned char *p = a, *q = b;
  for (; n; n--, p++, q++)
    if (*p != *q)
      return *p - *q;
  return 0;
}

void *memmove (void *dst, const void *src, size_t n)
{
  unsigned char *d = dst;
  const unsigned char *s = src;
  if (d < s)
    while (n--) *d++ = *s++;
  else
    while (n--) d[n] = s[n];
  return dst;
}

char *strchr (const char *s, int c)
{
  for (;; s++) {
    if (*s == (char) c) return (char *) s;
    if (!*s) return NULL;
  }
}

int tolower (int c) { return (c >= 'A' && c <= 'Z') ? c + 32 : c; }

int isxdigit (int c)
{
  return (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F');
}

void *memchr (const void *s, int c, size_t n)
{
  const unsigned char *p = s;
  for (; n; n--, p++)
    if (*p == (unsigned char) c)
      return (void *) p;
  return NULL;
}

int isdigit (int c) { return c >= '0' && c <= '9'; }

int isspace (int c)
{
  return c == ' ' || (c >= '\t' && c <= '\r');
}
