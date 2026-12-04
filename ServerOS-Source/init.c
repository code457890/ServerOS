#include <unistd.h>
#include <sys/mount.h>
#include <sys/wait.h>
#include <stdlib.h>

int main() {
    // Mount essential filesystems
    mount("proc", "/proc", "proc", 0, NULL);
    mount("sysfs", "/sys", "sysfs", 0, NULL);
    mount("devtmpfs", "/dev", "devtmpfs", 0, NULL);
    
    // Set hostname
    // (can't easily do this without exec, skip for now)
    
    // Start X11
    if (fork() == 0) {
        execl("/usr/bin/startx", "startx", "--", ":0", "vt7", NULL);
        _exit(1);
    }
    
    // Start bash
    execl("/usr/bin/bash", "bash", "-l", NULL);
    return 1;
}
