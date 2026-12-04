#include <unistd.h>
#include <sys/mount.h>
#include <sys/wait.h>
#include <stdlib.h>
#include <stdio.h>
#include <fcntl.h>
#include <sys/stat.h>

int main() {
    // Create directories
    mkdir("/proc", 0755);
    mkdir("/sys", 0755);
    mkdir("/dev", 0755);
    mkdir("/tmp", 0755);
    mkdir("/run", 0755);
    
    // Mount essential filesystems
    mount("proc", "/proc", "proc", 0, NULL);
    mount("sysfs", "/sys", "sysfs", 0, NULL);
    mount("devtmpfs", "/dev", "devtmpfs", 0, NULL);
    
    // Set hostname
    // (skip, handled by profile)
    
    // Set environment variables
    setenv("PS1", "Server# ", 1);
    setenv("PATH", "/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin", 1);
    setenv("HOME", "/root", 1);
    setenv("TERM", "linux", 1);
    
    // Start X11 in background
    if (fork() == 0) {
        execl("/usr/bin/startx", "startx", "--", ":0", "vt7", NULL);
        _exit(0);
    }
    
    // Start bash as login shell
    execl("/usr/bin/bash", "bash", "-l", NULL);
    
    // If bash fails, try sh
    execl("/bin/sh", "sh", NULL);
    
    return 1;
}
