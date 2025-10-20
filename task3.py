import sys                          
from pathlib import Path            
from colorama import Fore, Style, init  

init(autoreset=True)              
def get_system_structure(directory: Path, prefix: str = ""):
    if prefix == "":                # Print root directory header only once
        print(Fore.BLUE + "🏠 " + directory.name + "/" + Style.RESET_ALL)
    
    try:
        # Get and sort directory contents: folders first, then files (case-insensitive)
        items = sorted(directory.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
    except PermissionError:         # Handle directories with restricted access
        print(prefix + Fore.RED + "⚠ Access denied" + Style.RESET_ALL)
        return

    for i, item in enumerate(items):
        is_last = (i == len(items) - 1)          # True if this is the last item in the list
        connector = '└─' if is_last else '├─'    # Tree branch symbol: corner or tee
        extension = "    " if is_last else "|   "  # Indentation for next recursion level

        if item.is_dir():                        # If current item is a directory
            print(Fore.BLUE + prefix + connector + "📁 " + item.name + "/")
            get_system_structure(item, prefix + extension)  # Recurse into subdirectory
        else:                                    # If current item is a file
            print(Fore.GREEN + prefix + connector + "📄 " + item.name)

target_path = Path(sys.argv[1]).resolve()      # Convert input to absolute Path object

if not target_path.exists():                   # Check if path exists on filesystem
    print(Fore.RED + f"Error: Path '{target_path}' does not exist." + Style.RESET_ALL)
    sys.exit(1)

if not target_path.is_dir():                   # Ensure path points to a directory, not a file
    print(Fore.RED + f"Error: '{target_path}' is not a directory." + Style.RESET_ALL)
    sys.exit(1)

get_system_structure(target_path)              
