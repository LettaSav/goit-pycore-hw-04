from pathlib import Path

def total_salary(path):
    file_path = Path(path)                             # Convert to Path object (handles / and \ uniformly)
    try:
        salaries = []                                       
        with open(file_path, 'r', encoding='utf-8') as fh:  
            for line in fh:
                line = line.strip()                         # Remove whitespace/newlines
                if line:                                    # Skip empty lines
                    parts = line.split(',')                 # Split line into name and salary
                    if len(parts) == 2:                  
                        try:
                            salaries.append(int(parts[1].strip()))  # Convert salary to integer
                        except ValueError:                  
                            continue                        # Skip malformed salary entries
        total = sum(salaries)                               # Calculate total salary
        average = total / len(salaries) if salaries else 0.0  # Avoid division by zero
        return total, average                               # Return (total, average)
    except FileNotFoundError:
        print("File doesn't exist")                         # Notify if file is missing
        return 0, 0.0                                     

sum_salaries, average_salaries = total_salary(r"")         
print(f"Загальна сума заробітної плати: {sum_salaries}, Середня заробітна плата: {average_salaries}")