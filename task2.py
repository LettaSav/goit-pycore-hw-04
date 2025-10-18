from pathlib import Path

def get_cats_info(path):
    file_path = Path(path)                          # Convert string path to Path object
    cats = []                                              
    try:
        with open(file_path, 'r', encoding='utf-8') as fh:  
            for line in fh:
                line = line.strip()                     # Remove leading/trailing whitespace
                if line:                                # Skip empty lines
                    parts = line.split(',')             # Split line by comma into fields
                    if len(parts) == 3:                    
                        try: 
                            cat_dict = {
                                "id": parts[0].strip(),     
                                "name": parts[1].strip(),   
                                "age": parts[2].strip()     
                            }
                            cats.append(cat_dict)           # Add valid cat record to list
                        except TypeError:                 
                            continue                       
    except FileNotFoundError:
        print("File doesn't exist")                         # Notify user if file is missing
        return []                                           
    return cats                                             # Return list of cat dictionaries

print(get_cats_info((r"")))            