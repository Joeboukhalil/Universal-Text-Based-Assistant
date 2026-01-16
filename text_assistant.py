import os
import time
import shutil
import random

NOTES_FILE = "notes.txt"
TODO_FILE = "todo.txt"
REMINDER_FILE = "reminders.txt"
JOURNAL_DIR = "journal"

os.makedirs(JOURNAL_DIR, exist_ok=True)

def done():
    print("Done")

def main():
    print("Text Assistant Started")
    print("Type 'help' to see commands")

    while True:
        cmd = input(">> ").strip().lower()

        # TIME & DATE
        if cmd == "time":
            print("Time:", time.strftime("%H:%M"))

        elif cmd == "date":
            print("Date:", time.strftime("%A %d %B %Y"))

        elif cmd.startswith("world clock"):
            print("UTC Time:", time.strftime("%H:%M", time.gmtime()))

        # CALCULATOR
        elif cmd.startswith("calculate"):
            try:
                expr = cmd.replace("calculate", "")
                print("Result:", eval(expr))
            except:
                print("Error")

        # NOTES
        elif cmd.startswith("save note"):
            with open(NOTES_FILE, "a") as f:
                f.write(cmd.replace("save note", "").strip() + "\n")
            done()

        elif cmd.startswith("search notes"):
            word = cmd.replace("search notes", "").strip()
            with open(NOTES_FILE, "r") as f:
                for line in f:
                    if word in line:
                        print(line.strip())

        elif cmd.startswith("delete note"):
            keyword = cmd.replace("delete note", "").strip()
            lines = open(NOTES_FILE).readlines()
            with open(NOTES_FILE, "w") as f:
                for line in lines:
                    if keyword not in line:
                        f.write(line)
            done()

        elif cmd.startswith("daily journal"):
            text = cmd.replace("daily journal", "").strip()
            fname = f"{JOURNAL_DIR}/{time.strftime('%Y-%m-%d')}.txt"
            with open(fname, "a") as f:
                f.write(text + "\n")
            done()

        elif cmd == "export notes":
            shutil.copy(NOTES_FILE, "notes_export.txt")
            done()

        elif cmd == "backup notes":
            shutil.copy(NOTES_FILE, f"notes_backup_{int(time.time())}.txt")
            done()

        # FILE & SYSTEM
        elif cmd.startswith("open folder"):
            folder = cmd.replace("open folder", "").strip()
            if os.path.isdir(folder):
                os.system(f'ls "{folder}"')
                done()
            else:
                print("Folder not found")

        elif cmd.startswith("create folder"):
            os.makedirs(cmd.replace("create folder", "").strip(), exist_ok=True)
            done()

        elif cmd.startswith("create file"):
            open(cmd.replace("create file", "").strip(), "w").close()
            done()

        elif cmd.startswith("rename file"):
            _, old, new = cmd.split()
            os.rename(old, new)
            done()

        elif cmd.startswith("move file"):
            _, file, dest = cmd.split()
            shutil.move(file, dest)
            done()

        elif cmd == "disk space":
            total, used, free = shutil.disk_usage("/")
            print("Free space:", free // (1024**2), "MB")

        # UTILITIES
        elif cmd.startswith("random"):
            print(random.randint(1, 100))

        elif cmd.startswith("text count"):
            file = cmd.replace("text count", "").strip()
            if os.path.exists(file):
                text = open(file).read()
                print("Words:", len(text.split()))
            else:
                print("File not found")

        elif cmd.startswith("todo add"):
            with open(TODO_FILE, "a") as f:
                f.write(cmd.replace("todo add", "").strip() + "\n")
            done()

        elif cmd == "todo list":
            if os.path.exists(TODO_FILE):
                print(open(TODO_FILE).read())

        elif cmd == "exit":
            done()
            break

        elif cmd == "help":
            print("""
time | date | world clock
calculate <expr>
save note <text>
search notes <word>
delete note <word>
daily journal <text>
export notes | backup notes
open folder <name>
create folder <name>
create file <name>
rename file <old> <new>
move file <file> <folder>
disk space
random
text count <file>
todo add <task>
todo list
exit
""")

        else:
            print("Unknown command")

if __name__ == "__main__":
    main()