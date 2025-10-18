from colorama import Fore, Style
from pathlib import Path
def get_system_structure(directory, prefix=""):
    if prefix == "":                               # Show the main folder
        print(Fore.BLUE + "🏠" + " " +  directory.name +  "/" + Style.RESET_ALL)
    try:
        files = list(directory.iterdir()) 
    except PermissionError:                        # Check if file is exist
        print(prefix + Fore.RED + "⚠ Access denied" + Style.RESET_ALL)
        return
    for index, dir in enumerate(files):
        last_element=index==len(files)-1            # Check if its the last element
        connector = '└─' if last_element else '├─'
        if dir.is_dir():                             # Check if its folder
            res = Fore.BLUE + ("    " if last_element else "|   ") 
            print(Fore.BLUE+ prefix+connector  + "📁"+ " "  + dir.name + "/")
            get_system_structure(dir, prefix + res)
        elif dir.is_file(): # Check if its file
            print( prefix + Fore.GREEN + connector + "📄" + " " +  dir.name)
        else:
            print(Fore.RED + dir + "⚠ Its not a path")
        
get_system_structure(Path(r""))
