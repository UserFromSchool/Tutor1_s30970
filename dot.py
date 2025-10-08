import os, sys

def show_help():
    print("Script lists all files and folders beggining with a dot in the current directory and subdirectories. It is not recursive.")

if '--help' in sys.argv:
    show_help()
    sys.exit(0)

for root, dirs, files in os.walk('.'):
    for name in dirs + files:
        if name.startswith('.'):
            print(os.path.join(root, name))
