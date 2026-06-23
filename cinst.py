#!/usr/bin/env python3
import sys
from cinstfunc import install

def main():
    # sys.argv[0] is 'cinst.py'
    # sys.argv[1] is 'install'
    # sys.argv[2] is the URL string
    
    if len(sys.argv) < 3:
        print("Usage: python3 cinst.py install <author/repo/file>")
        return

    command = sys.argv[1]
    target = sys.argv[2]

    if command == "install":
        install(target)
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()