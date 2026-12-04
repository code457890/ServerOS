#include "window.h"
#include "mouse.h"
#include "vbe.h"

namespace wm {

static const int BORDER = 4;
static const int TITLE_H = 20;
static const int BTN_SIZE = 16;
static const int BTN_GAP = 2;

static Window* windows[8];
static int num_windows = 0;
static Window* focused = nullptr;
static Window* dragging = nullptr;
static int drag_offset_x = 0;
static int drag_offset_y = 0;

// Colors (Windows 3.1 style)
static Color C_BG = {0, 128, 128};          // teal desktop
static Color C_TITLE_ACTIVE = {0, 0, 128};  // dark blue
static Color C_TITLE_INACTIVE = {128, 128, 128}; // gray
static Color C_TITLE_TEXT = {255, 255, 255};
static Color C_BORDER = {192, 192, 192};    // light gray
static Color C_BTN_FACE = {192, 192, 192};
static Color C_BTN_SHADOW = {128, 128, 128};
static Color C_BTN_HIGHLIGHT = {255, 255, 255};
static Color C_BTN_TEXT = {0, 0, 0};
static Color C_WINDOW_BG = {255, 255, 255};

void init() {
    num_windows = 0;
    focused = nullptr;
    dragging = nullptr;
}

void addWindow(Window* win) {
    if (num_windows < 8) {
        windows[num_windows++] = win;
        win->active = true;
        focusWindow(win);
    }
}

void removeWindow(Window* win) {
    for (int i = 0; i < num_windows; i++) {
        if (windows[i] == win) {
            for (int j = i; j < num_windows - 1; j++) {
                windows[j] = windows[j + 1];
            }
            num_windows--;
            break;
        }
    }
    if (focused == win) {
        focused = (num_windows > 0) ? windows[num_windows - 1] : nullptr;
        if (focused) focused->active = true;
    }
}

void focusWindow(Window* win) {
    if (focused && focused != win) {
        focused->active = false;
    }
    focused = win;
    if (win) win->active = true;
    // Move to front
    for (int i = 0; i < num_windows; i++) {
        if (windows[i] == win) {
            for (int j = i; j < num_windows - 1; j++) {
                windows[j] = windows[j + 1];
            }
            windows[num_windows - 1] = win;
            break;
        }
    }
}

bool hitClose(Window* win, int mx, int my) {
    int bx = win->x + win->w - BORDER - BTN_SIZE - BTN_GAP;
    int by = win->y + (TITLE_H - BTN_SIZE) / 2;
    return mx >= bx && mx < bx + BTN_SIZE && my >= by && my < by + BTN_SIZE;
}

bool hitMinimize(Window* win, int mx, int my) {
    int bx = win->x + win->w - BORDER - BTN_SIZE * 3 - BTN_GAP * 3;
    int by = win->y + (TITLE_H - BTN_SIZE) / 2;
    return mx >= bx && mx < bx + BTN_SIZE && my >= by && my < by + BTN_SIZE;
}

bool hitMaximize(Window* win, int mx, int my) {
    int bx = win->x + win->w - BORDER - BTN_SIZE * 2 - BTN_GAP * 2;
    int by = win->y + (TITLE_H - BTN_SIZE) / 2;
    return mx >= bx && mx < bx + BTN_SIZE && my >= by && my < by + BTN_SIZE;
}

bool hitTitleBar(Window* win, int mx, int my) {
    return mx >= win->x + BORDER && mx < win->x + win->w - BORDER &&
           my >= win->y + BORDER && my < win->y + BORDER + TITLE_H;
}

void drawButton(int x, int y, int size, const char* label, Color face, Color shadow, Color highlight) {
    // Button face
    gfx::fillrect(x, y, size, size, face);
    // Highlight (top-left)
    gfx::hline(x, x + size - 1, y, highlight);
    gfx::vline(x, y, y + size - 1, highlight);
    // Shadow (bottom-right)
    gfx::hline(x, x + size - 1, y + size - 1, shadow);
    gfx::vline(x + size - 1, y, y + size - 1, shadow);
    // Label
    if (label) {
        gfx::print(label, x + 4, y + 4, Color{0,0,0}, face);
    }
}

void drawTitleBar(Window* win) {
    Color title_color = win->active ? C_TITLE_ACTIVE : C_TITLE_INACTIVE;
    // Title bar background
    gfx::fillrect(win->x + BORDER, win->y + BORDER, win->w - BORDER * 2, TITLE_H, title_color);
    // Title text
    gfx::print(win->title, win->x + BORDER + 4, win->y + BORDER + 4, C_TITLE_TEXT, title_color);
    // Buttons (right side)
    int by = win->y + BORDER + (TITLE_H - BTN_SIZE) / 2;
    // Close button
    int cx = win->x + win->w - BORDER - BTN_SIZE - BTN_GAP;
    drawButton(cx, by, BTN_SIZE, "x", C_BTN_FACE, C_BTN_SHADOW, C_BTN_HIGHLIGHT);
    // Maximize button
    int mx = win->x + win->w - BORDER - BTN_SIZE * 2 - BTN_GAP * 2;
    drawButton(mx, by, BTN_SIZE, "^", C_BTN_FACE, C_BTN_SHADOW, C_BTN_HIGHLIGHT);
    // Minimize button
    int mnx = win->x + win->w - BORDER - BTN_SIZE * 3 - BTN_GAP * 3;
    drawButton(mnx, by, BTN_SIZE, "_", C_BTN_FACE, C_BTN_SHADOW, C_BTN_HIGHLIGHT);
}

void drawBorder(Window* win) {
    // Outer border (3D raised)
    // Top
    gfx::hline(win->x, win->x + win->w - 1, win->y, C_BTN_HIGHLIGHT);
    gfx::hline(win->x, win->x + win->w - 1, win->y + 1, C_BTN_HIGHLIGHT);
    // Left
    gfx::vline(win->x, win->y, win->y + win->h - 1, C_BTN_HIGHLIGHT);
    gfx::vline(win->x + 1, win->y, win->y + win->h - 1, C_BTN_HIGHLIGHT);
    // Bottom
    gfx::hline(win->x, win->x + win->w - 1, win->y + win->h - 1, C_BTN_SHADOW);
    gfx::hline(win->x, win->x + win->w - 1, win->y + win->h - 2, C_BTN_SHADOW);
    // Right
    gfx::vline(win->x + win->w - 1, win->y, win->y + win->h - 1, C_BTN_SHADOW);
    gfx::vline(win->x + win->w - 2, win->y, win->y + win->h - 1, C_BTN_SHADOW);
    // Inner border
    gfx::rect(win->x + BORDER - 1, win->y + BORDER - 1, win->w - (BORDER - 1) * 2, win->h - (BORDER - 1) * 2, C_BORDER);
}

void drawWindow(Window* win) {
    if (win->minimized) return;
    
    // Window background
    gfx::fillrect(win->x + BORDER, win->y + BORDER + TITLE_H, 
                  win->w - BORDER * 2, win->h - BORDER * 2 - TITLE_H, C_WINDOW_BG);
    
    // Content area
    win->content_x = win->x + BORDER;
    win->content_y = win->y + BORDER + TITLE_H;
    win->content_w = win->w - BORDER * 2;
    win->content_h = win->h - BORDER * 2 - TITLE_H;
    
    drawBorder(win);
    drawTitleBar(win);
}

void drawAllWindows() {
    // Draw desktop background
    gfx::clear(C_BG);
    
    // Draw all windows (back to front)
    for (int i = 0; i < num_windows; i++) {
        drawWindow(windows[i]);
    }
}

void handleMouse(int mx, int my, bool clicked) {
    // Update cursor position (clamp)
    if (mx < 0) mx = 0;
    if (my < 0) my = 0;
    if (mx >= video.width) mx = video.width - 1;
    if (my >= video.height) my = video.height - 1;
    
    mouse::cursor_x = mx;
    mouse::cursor_y = my;
    
    if (clicked) {
        // Check if clicking on a window
        for (int i = num_windows - 1; i >= 0; i--) {
            Window* win = windows[i];
            if (win->minimized) continue;
            
            // Check close button
            if (hitClose(win, mx, my)) {
                removeWindow(win);
                return;
            }
            // Check minimize
            if (hitMinimize(win, mx, my)) {
                win->minimized = true;
                return;
            }
            // Check maximize
            if (hitMaximize(win, mx, my)) {
                if (win->maximized) {
                    // Restore
                    win->x = 50; win->y = 50;
                    win->w = 300; win->h = 200;
                    win->maximized = false;
                } else {
                    win->x = 0; win->y = 0;
                    win->w = video.width; win->h = video.height;
                    win->maximized = true;
                }
                return;
            }
            // Check title bar (for dragging)
            if (hitTitleBar(win, mx, my)) {
                focusWindow(win);
                dragging = win;
                drag_offset_x = mx - win->x;
                drag_offset_y = my - win->y;
                return;
            }
            // Check if inside window (focus)
            if (mx >= win->x && mx < win->x + win->w &&
                my >= win->y && my < win->y + win->h) {
                focusWindow(win);
                return;
            }
        }
    }
    
    // Handle dragging
    if (dragging) {
        if (mouse::left_btn) {
            dragging->x = mx - drag_offset_x;
            dragging->y = my - drag_offset_y;
        } else {
            dragging = nullptr;
        }
    }
}

} // namespace wm
