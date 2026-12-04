#include <unistd.h>
#include <stdlib.h>
#include <stdio.h>

int main() {
    // Just exec bash - nothing else
    execl("/usr/bin/bash", "bash", "-l", NULL);
    
    // If bash fails, try sh
    execl("/bin/sh", "sh", NULL);
    
    // If everything fails
    return 1;
}
