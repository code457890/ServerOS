#ifndef MOUSE_H
#define MOUSE_H

#include "types.h"

namespace mouse {

void init();
// Call frequently to update cursor position
void update();
// Returns true if left button was just clicked
bool clicked();
// Current cursor position
extern int cursor_x;
extern int cursor_y;
// Button states
extern bool left_btn;
extern bool right_btn;

} // namespace mouse

#endif
