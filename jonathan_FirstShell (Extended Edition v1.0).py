import os
import platform
import subprocess
import datetime
import shlex  # For parsing commands with quoted arguments
import pyfiglet # For ASCII art

# COLORS for terminal output
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

def run_shell():
    # Clear terminal on shell startup
    os.system("cls" if platform.system() == "Windows" else "clear")
    history = []  # Stores command history

    print(f"{CYAN}Welcome to JDLS Shell! Type 'help' or '?' for a list of commands.{RESET}")

    # Display ASCII art title
    ascii_art = pyfiglet.figlet_format("JDLS Shell", font="slant")
    print(f"{CYAN}{ascii_art}{RESET}")


    while True:
        current_dir = os.getcwd()  # Get current working directory
        prompt = f"{CYAN}{current_dir} - JDLS_Shell> {RESET}"  # Shell prompt
        command = input(prompt).strip()  # Read user input

        history.append(command)  # Add command to history

        if not command:
            continue  # Ignore empty input

        # ==== BUILT-IN COMMANDS ====

        # Exit the shell
        if command.lower() in ["exit", "quit", "end"]:
            os.system("cls" if platform.system() == "Windows" else "clear")
            print(f"{CYAN}Shell closed. Thank you for using JDLS Shell!{RESET}")
            print(f"{CYAN}Made By: Jonathan G. De Los Santos (M068 - CSSA101){RESET}")
            print(f"{CYAN}{ascii_art}{RESET}")
            break

        # Show command history
        if command.lower() == "history":
            print(f"{YELLOW}Your Command History:{RESET}")
            for cmd in history:
                print(f"{CYAN}{cmd}{RESET}")
            continue

        # Display help message
        if command.lower() in ["help", "?"]:
            print(f"{YELLOW}JDLS Shell - Built-in Commands:{RESET}")
            print(f"{CYAN}Navigation:{RESET}")
            print(f"  {CYAN}cd <path>{RESET}         Change directory to <path>")
            print(f"  {CYAN}pwd{RESET}              Show current working directory")
            print(f"  {CYAN}clear{RESET} / {CYAN}clr{RESET}            Clear the screen")
            print()
            print(f"{CYAN}File Operations:{RESET}")
            print(f"  {CYAN}touch <file>{RESET}      Create a file named <file>")
            print(f"  {CYAN}rm <file>{RESET}         Delete a file named <file>")
            print(f"  {CYAN}mkdir <dir>{RESET}       Create a directory named <dir>")
            print(f"  {CYAN}cdr <file> <folder>{RESET} Move <file> into <folder>")
            print(f"  {CYAN}mkf <filename> <type>{RESET} Create a file: <filename>.<type>")
            print(f"  {CYAN}rnm <oldname> <newname>{RESET} Rename <oldname> to <newname>")
            print(f"  {CYAN}fsz <file> [KB|MB|GB|TB]{RESET} Show size of <file> in chosen units (default MB)")
            print()
            print(f"{CYAN}Others:{RESET}")
            print(f"  {CYAN}echo <text>{RESET}       Print <text> to the screen")
            print(f"  {CYAN}time{RESET}             Show current date and time")
            print(f"  {CYAN}history{RESET}          Show command history")
            print(f"  {CYAN}help{RESET}             Show this help message")
            print(f"  {CYAN}exit{RESET} / {CYAN}quit{RESET} / {CYAN}end{RESET}      Exit the shell")
            print()
            print(f"{YELLOW}Note:{RESET} For file/folder names with spaces, use quotes. Example: rnm \"old name.txt\" \"new name.txt\"")
            continue

        # Change directory
        if command.startswith("cd "):
            parts = shlex.split(command)
            if len(parts) == 2:
                path = parts[1]
                try:
                    os.chdir(path)
                except FileNotFoundError:
                    print(f"{YELLOW}Error: Directory '{path}' does not exist.{RESET}")
                except NotADirectoryError:
                    print(f"{YELLOW}Error: '{path}' is not a directory.{RESET}")
                except PermissionError:
                    print(f"{YELLOW}Error: Permission denied for '{path}'.{RESET}")
                except Exception as e:
                    print(f"{YELLOW}Error changing directory: {e}{RESET}")
            else:
                print(f"{YELLOW}Usage: cd <path>{RESET}")
            continue

        # Clear the screen
        if command.lower() in ["clear", "clr"]:
            os.system("cls" if platform.system() == "Windows" else "clear")
            continue

        # Show current time
        if command.lower() == "time":
            now = datetime.datetime.now()
            print(f"{YELLOW}Current time: {now.strftime('%Y-%m-%d %H:%M:%S')}{RESET}")
            continue
        
        # Create a file
        if command.startswith("touch "):
            parts = shlex.split(command)
            if len(parts) == 2:
                filename = parts[1]
                if os.path.exists(filename):
                    print(f"{YELLOW}Error: File '{filename}' already exists.{RESET}")
                else:
                    open(filename, 'a').close()
                    print(f"{YELLOW}Created file: {filename}{RESET}")
            else:
                print(f"{YELLOW}Usage: touch <file>{RESET}")
            continue

        # Delete a file
        if command.startswith("rm "):
            parts = shlex.split(command)
            if len(parts) == 2:
                filename = parts[1]
                if not os.path.exists(filename):
                    print(f"{YELLOW}Error: File '{filename}' does not exist.{RESET}")
                else:
                    try:
                        os.remove(filename)
                        print(f"{YELLOW}Deleted file: {filename}{RESET}")
                    except Exception as e:
                        print(f"{YELLOW}Error deleting file: {e}{RESET}")
            else:
                print(f"{YELLOW}Usage: rm <file>{RESET}")
            continue

        # Show current working directory
        if command.lower() == "pwd":
            print(f"{YELLOW}{os.getcwd()}{RESET}")
            continue

        # Print text to the screen
        if command.startswith("echo "):
            print(f"{YELLOW}{command[5:]}{RESET}")
            continue

        # Create a directory
        if command.startswith("mkdir "):
            parts = shlex.split(command)
            if len(parts) == 2:
                dirname = parts[1]
                if os.path.exists(dirname):
                    print(f"{YELLOW}Error: Directory '{dirname}' already exists.{RESET}")
                else:
                    try:
                        os.mkdir(dirname)
                        print(f"{YELLOW}Created directory: {dirname}{RESET}")
                    except Exception as e:
                        print(f"{YELLOW}Error creating directory: {e}{RESET}")
            else:
                print(f"{YELLOW}Usage: mkdir <dir>{RESET}")
            continue

        # Move a file into a folder
        if command.startswith("cdr "):
            parts = shlex.split(command)
            if len(parts) == 3:
                file1, folder1 = parts[1], parts[2]
                if not os.path.isfile(file1):
                    print(f"{YELLOW}Error: File '{file1}' does not exist.{RESET}")
                elif not os.path.isdir(folder1):
                    print(f"{YELLOW}Error: Folder '{folder1}' does not exist.{RESET}")
                else:
                    try:
                        os.rename(file1, os.path.join(folder1, os.path.basename(file1)))
                        print(f"{YELLOW}Moved {file1} to {folder1}{RESET}")
                    except Exception as e:
                        print(f"{YELLOW}Error moving file: {e}{RESET}")
            else:
                print(f"{YELLOW}Usage: cdr <file> <folder>{RESET}")
            continue

        # Create a file with a specific extension
        if command.startswith("mkf "):
            parts = shlex.split(command)
            if len(parts) == 3:
                filename, ext = parts[1], parts[2]
                full_name = f"{filename}.{ext}"
                if os.path.exists(full_name):
                    print(f"{YELLOW}Error: File '{full_name}' already exists.{RESET}")
                else:
                    try:
                        open(full_name, 'a').close()
                        print(f"{YELLOW}Created file: {full_name}{RESET}")
                    except Exception as e:
                        print(f"{YELLOW}Error creating file: {e}{RESET}")
            else:
                print(f"{YELLOW}Usage: mkf <filename> <type>{RESET}")
            continue

        # Rename a file or directory
        if command.startswith("rnm "):
            parts = shlex.split(command)
            if len(parts) == 3:
                oldname, newname = parts[1], parts[2]
                if not os.path.exists(oldname):
                    print(f"{YELLOW}Error: '{oldname}' does not exist.{RESET}")
                elif os.path.exists(newname):
                    print(f"{YELLOW}Error: Target '{newname}' already exists.{RESET}")
                else:
                    try:
                        os.rename(oldname, newname)
                        print(f"{YELLOW}Renamed {oldname} to {newname}{RESET}")
                    except Exception as e:
                        print(f"{YELLOW}Error renaming file: {e}{RESET}")
            else:
                print(f"{YELLOW}Usage: rnm <oldname> <newname>{RESET}")
            continue
        
        # Show file size in chosen units
        if command.startswith("fsz "):
            parts = shlex.split(command)
            if len(parts) >= 2:
                filename = parts[1]
                conv_type = parts[2].upper() if len(parts) == 3 else "MB"
                if not os.path.isfile(filename):
                    print(f"{YELLOW}Error: File '{filename}' does not exist.{RESET}")
                else:
                    size_bytes = os.path.getsize(filename)
                    units = {
                        "KB": 1024,
                        "MB": 1024**2,
                        "GB": 1024**3,
                        "TB": 1024**4
                    }
                    if conv_type not in units:
                        print(f"{YELLOW}Error: Unknown conversion type '{conv_type}'. Use KB, MB, GB, or TB.{RESET}")
                    else:
                        size = size_bytes / units[conv_type]
                        if size < 0.01 and size_bytes > 0:
                            print(f"{YELLOW}Size of '{filename}': {size_bytes} bytes (<0.01 {conv_type}){RESET}")
                        else:
                            print(f"{YELLOW}Size of '{filename}': {size:.4f} {conv_type}{RESET}")
            else:
                print(f"{YELLOW}Usage: fsz <file> [KB|MB|GB|TB]{RESET}")
            continue

        # ==== PLATFORM-SPECIFIC COMMANDS ADJUSTMENTS ====
        system = platform.system()
        if system == "Windows":
            # Map Unix commands to Windows equivalents
            if command == "ls":
                command = "dir"
            elif command.startswith("cat "):
                command = command.replace("cat", "type", 1)
        elif system in ["Linux", "Darwin"]:
            # Map Windows commands to Unix equivalents
            if command == "dir":
                command = "ls"
            elif command.startswith("type "):
                command = command.replace("type", "cat", 1)

        # ==== EXECUTE EXTERNAL COMMANDS ====
        try:
            subprocess.run(command, shell=True)
        except FileNotFoundError:
            print(f"{YELLOW}Command not found.{RESET}")
        except Exception as e:
            print(f"{YELLOW}Error executing command: {e}{RESET}")

# Entry point: start the shell
run_shell()
