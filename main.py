import fileHelpers
import target 

def main():
    """
    Create demo presentation of a buildsystem with multiple targets.
    """
    t1 = target.create_target("main.o", {"main.c", "defs.h"}, "python --version")
    t2 = target.create_target("main.c", {"app.h"}, "")
    
    target.build("main.o")
    

if (__name__ == "__main__"):
    main()