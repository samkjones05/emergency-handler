import os
import bcrypt
from emergency_queue import EmergencyQueue
from emergency_call import EmergencyCall
import json

def save_all_queues():
    data = [q.to_dict() for q in EmergencyQueue.all_queues.values()]
    with open("queues.json", "w") as f:
        json.dump(data, f, indent=4)


def load_all_queues():
    try:
        with open("queues.json", "r") as f:
            data = json.load(f)
        for qdata in data:
            EmergencyQueue.from_dict(qdata)
    except (FileNotFoundError, json.JSONDecodeError):
        pass


def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')


def password_checker(password):
    return 5 <= len(password) <= 15


def size_checker(size):
    try:
        return 1 <= int(size) <= 100
    except ValueError:
        return False


def k_checker(k):
    try:
        int(k)
        return True
    except ValueError:
        return False


def get_valid_input(prompt, validator, invalid_message):
    while True:
        clear_console()
        value = input(prompt)
        if validator(value):
            return value
        else:
            clear_console()
            input(invalid_message)


def hash_password(password):
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password, salt)


def make_new_queue():
    password = get_valid_input(
        """Please enter the password you would like for your queue.
Make sure it is between 5 and 15 characters.\n""",
        password_checker,
        "Invalid length. Press enter to try again."
    )
    clear_console()
    max_size = int(get_valid_input(
        "Please enter the maximum size of the queue (1-100 calls).\n",
        size_checker,
        "Invalid size. Press enter to try again."
    ))
    clear_console()
    hashed = hash_password(password.encode('utf-8'))
    eq = EmergencyQueue(hashed, max_size)
    input("Queue generated! Press enter to continue.")
    return eq


def retrieve_queue():
    password = get_valid_input(
        """Please enter the password for your queue.
Make sure it is between 5 and 15 characters.\n""",
        password_checker,
        "Invalid password length. Press enter to try again."
    )
    password_bytes = password.encode('utf-8')
    found = False
    eq = None
    for queue in EmergencyQueue.all_queues.values():
        if bcrypt.checkpw(password_bytes, queue.passhashed):
            found = True
            eq = queue
            break
    if not found:
        clear_console()
        input("Password not found in queue list. Press enter to continue.")
        return None
    clear_console()
    input("Queue retrieved! Press enter to continue.")
    return eq


def enqueue(eq: EmergencyQueue):
    if eq.is_full():
        input("Queue is full. Press enter to continue.")
        return
    caller_name = get_valid_input(
        """Please enter name of caller (format: Forename Surname)
Name Rules:
- English characters (including hyphens and apostrophes)
- Forename and Surname both being between 2 and 15 characters.\n""",
        EmergencyCall.validate_caller_name,
        "Invalid name. Press enter to continue."
    )
    caller_name = EmergencyCall.format_name(caller_name)
    emergency_type = int(get_valid_input(
        """Please enter emergency type.
1. Fire
2. Medical
3. Police\n""",
        EmergencyCall.validate_emergency_type,
        "Invalid type. Press enter to continue."
    ))
    emergency_type = EmergencyCall.map_type(emergency_type)
    severity_level = int(get_valid_input(
        "Please enter severity level (1: lowest, 5: highest)\n",
        EmergencyCall.validate_severity_level,
        "Invalid severity level. Press enter to continue."
    ))
    dispatcher_notes = input("Please enter any dispatcher notes (if needed):\n")
    eq.enqueue(EmergencyCall(caller_name, emergency_type, severity_level, dispatcher_notes))
    input("New call enqueued. Press enter to continue.")


def dequeue(eq):
    if eq.is_empty():
        input("Queue is empty. Press enter to continue.")
        return
    print(eq.dequeue())
    input("Please press enter to continue.")


def peek(eq):
    if eq.is_empty():
        input("Queue is empty. Press enter to continue.")
        return
    print(eq.peek())
    input("Please press enter to continue.")


def to_string(eq):
    print(eq.to_string())
    input("Please press enter to continue.")


def dequeue_first_k(eq: EmergencyQueue):
    if eq.is_empty():
        input("Queue is empty. Press enter to continue.")
        return
    while True:
        clear_console()
        k = int(get_valid_input(
            "Please enter amount to dequeue.\n",
            k_checker,
            "Not an integer. Press enter to try again."
        ))
        if k <= eq.size:
            for _ in range(k):
                print(eq.dequeue())
            input("Operation complete. Press enter to continue.")
            return
        else:
            clear_console()
            input("k larger than amount of calls in queue. Press enter to try again.")


def retrieve_by_type(eq):
    emergency_type = int(get_valid_input(
        """Please enter emergency type.
1. Fire
2. Medical
3. Police\n""",
        EmergencyCall.validate_emergency_type,
        "Invalid type. Press enter to continue."
    ))
    emergency_type = EmergencyCall.map_type(emergency_type)
    print(eq.retrieve_by_type(emergency_type))
    input("Please press enter to continue.")


def sorted_calls(eq):
    print(eq.sorted_calls())
    input("Please press enter to continue.")


def menu(eq: EmergencyQueue):
    operations = {
        "1": enqueue,
        "2": dequeue,
        "3": dequeue_first_k,
        "4": peek,
        "5": to_string,
        "6": retrieve_by_type,
        "7": sorted_calls
    }

    while True:
        clear_console()
        selection = input("""Please select operation.
1. Add call to queue (enqueue)
2. Remove oldest call in queue (dequeue)
3. Remove k oldest calls in queue 
4. Peek at oldest call in queue
5. Print out all calls in queue
6. Print out calls by a certain emergency type
7. Print out all calls in queue (sorted - by severity level, caller name)
8. Exit program without saving
9. Save and exit program\n""")

        if selection in operations:
            clear_console()
            operations[selection](eq)
        elif selection == "8":
            input("Exiting program. Press enter to close.")
            exit(0)
        elif selection == "9":
            clear_console()
            input("Exiting program. Press enter to close.")
            save_all_queues()
            exit(0)
        else:
            clear_console()
            input("Invalid selection. Press enter to try again.")


def greeting():
    while True:
        clear_console()
        selection = input("Welcome! Would you like to:\n1. Create new queue\n2. Use password to access queue\n")
        if selection == "1":
            clear_console()
            eq = make_new_queue()
            menu(eq)
        elif selection == "2":
            if EmergencyQueue.all_queues:
                clear_console()
                eq = retrieve_queue()
                if eq:
                    menu(eq)
            else:
                clear_console()
                input("Queue list is empty. Press enter to try again.")
        else:
            clear_console()
            input("Invalid option selected. Press enter to try again.")


if __name__ == "__main__":
    load_all_queues()
    greeting()
