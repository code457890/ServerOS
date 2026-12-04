#ifndef WINDOW_H
#define WINDOW_H

#include "types.h"
#include "gfx.h"

struct Window {
    int x, y;
    int w, h;
    const char* title;
    bool active;
    bool minimized;
    bool maximized;
    // Window content area (inside borders)
    int content_x, content_y;
    int content_w, content_h;
};

namespace wm {
    void init();
    void addWindow(Window* win);
    void removeWindow(Window* win);
    void focusWindow(Window* win);
    void drawAllWindows();
    void drawWindow(Window* win);
    // Handle mouse input
    void handleMouse(int mx, int my, bool clicked);
    // Window decorations
    void drawTitleBar(Window* win);
    void drawBorder(Window* win);
    // Title bar buttons
    bool hitClose(Window* win, int mx, int my);
    bool hitMinimize(Window* win, int mx, int my);
    bool hitMaximize(Window* win, int mx, int my);
    bool hitTitleBar(Window* win, int mx, int my);
}

#endif
