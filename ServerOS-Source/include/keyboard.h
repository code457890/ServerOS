#ifndef KEYBOARD_H
#define KEYBOARD_H

#include "types.h"

namespace keyboard {

void init();
// Returns true if a key is available; writes ascii to *c
bool poll(char* c);
// Blocking read
char readChar();
// Ring buffer for typed input (line buffer)
extern char line_buf[256];
extern int line_len;
extern bool line_ready;

} // namespace keyboard

#endif
