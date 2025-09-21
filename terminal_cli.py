# terminal_cli.py
from terminal_core import Terminal
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def prompt_for(t: Terminal):
    # friendly prompt: show path relative to root
    rel = os.path.relpath(t.cwd, t.root)
    if rel == '.':
        rel = '/'
    return f"{rel} >>> "

def main():
    t = Terminal()
    clear_screen()
    print("Python Command Terminal (sandbox). Type 'help' for commands.")
    while True:
        try:
            line = input(prompt_for(t)).strip()
            out = t.handle(line)
            if out == "__clear__":
                clear_screen()
                continue
            if out == "__exit__":
                print("Bye.")
                break
            if out:
                print(out)
        except KeyboardInterrupt:
            print("\n(Use 'exit' to quit.)")
        except Exception as e:
            print(f"Runtime error: {e}")

if __name__ == '__main__':
    main()
