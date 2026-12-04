p = '/mnt/c/Users/fredd/myos/src/kernel.cpp'
s = open(p).read()
old = '''    char line[128];
    while (true) {
        vga::print("myos> ", vga::LIGHT_GREEN);
        keyboard::readLine(line, sizeof(line));'''
new = '''    char line[128];
    while (true) {
        vga::print("myos> ", vga::LIGHT_GREEN);
        int len = 0;
        while (len < 127) {
            char c = keyboard::readChar();
            if (c == '\\n') {
                vga::putc('\\n');
                break;
            }
            if (c == '\\b') {
                if (len > 0) {
                    len--;
                    vga::putc('\\b');
                    vga::putc(' ');
                    vga::putc('\\b');
                }
                continue;
            }
            line[len++] = c;
            vga::putc(c);
        }
        line[len] = '\\0';'''
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
