def parse_input(user_input):
    parts = user_input.strip().split()   # Split input into words after trimming whitespace
    if not parts:
        return "", []                    # Return empty command and args if input is blank
    cmd = parts[0].lower()               # First word = command (case-insensitive)
    args = parts[1:]                       
    return cmd, args


def add_contact(args, contacts):
    if len(args) != 2:
        return "Error: Please provide a name and a phone number."  # Require exactly 2 arguments
    name, phone = args
    if name in contacts:
        return f"Error: Contact '{name}' already exists."   # Prevent duplicate contacts
    contacts[name] = phone                                  # Store new contact
    return "Contact added."


def change_contact(args, contacts):
    if len(args) != 2:
        return "Error: Please provide a name and a new phone number."  # Require name + new phone
    name, new_phone = args
    if name not in contacts: 
        return "Error: Contact not found."                  # Can't update non-existent contact
    else:
        contacts[name] = new_phone                          # Update existing contact's phone
        return "Contact updated."
     

def show_phone(args, contacts):
    if len(args) != 1:
        return "Error: Please provide a name."              # Require 1 argument (name)
    name = args[0]
    if name not in contacts:
        return "Error: Contact not found."                  # Contact must exist
    else:
        return contacts[name]                               # Return stored phone number


def show_all(contacts):
    if not contacts:
        return "No contacts saved."                         # Handle empty contact list
    result = []
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")                   # Format each contact as "name: phone"
    return "\n".join(result)                                # Combine all contacts into multiline string
     
     
def main():
    contacts = {}                                         
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)             # Parse user input into command + args

        if command in ["close", "exit"]:
            print("Good bye!")
            break                                           
        elif command == "hello":
            print("How can I help you?")                    
        elif command == "add":
            print(add_contact(args, contacts))            
        elif command == "change":
            print(change_contact(args, contacts))          
        elif command == "phone":
            print(show_phone(args, contacts))               
        elif command == "all":
            print(show_all(contacts))                       
        else:
            print("Invalid command.")                       # Handle unrecognized commands


if __name__ == "__main__":
    main()                                                  
