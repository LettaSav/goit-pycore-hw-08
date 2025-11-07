
import random
from rich.console import Console 
from src.messages import WELCOME_MESSAGES, GOODBYE_MESSAGES, SAVED_MESSAGES, HELLO_MESSAGES, MAGENTA_BOLD
from src.helper_fun import (parse_input, save_data, load_data, add_contact, change_contact, show_phone, show_all,
                           add_birthday, show_birthday, birthdays)
from src.classes import completer
from prompt_toolkit import PromptSession
from prompt_toolkit.styles import Style

console = Console()
session = PromptSession()
PROMPT_STYLE = Style.from_dict({'prompt': 'bold magenta'})

def main():
    book = load_data()
    console.clear()
    console.print(random.choice(WELCOME_MESSAGES))
    console.print()
    while True:
        user_input = session.prompt([("class:prompt", "Enter a command ➤  ")], completer = completer,
                                    style=PROMPT_STYLE, reserve_space_for_menu = 4, complete_while_typing = True)
        console.print()
        command, args = parse_input(user_input)

        match command:
            case "close" | "exit":
                console.print(random.choice(GOODBYE_MESSAGES))
                console.print()
                with console.status("[bold yellow]Frantically pickling your fragile social life... 🥒[/bold yellow]"):
                    save_data(book)
                    console.print(random.choice(SAVED_MESSAGES))
                    console.print()
                break
            case "hello":
                console.print(random.choice(HELLO_MESSAGES))
                console.print()
            case "add":
                console.print(add_contact(args, book))
                console.print()
            case "change":
                console.print(change_contact(args, book))       
                console.print()
            case "phone":
                console.print(show_phone(args, book))
                console.print()
            case "all":
                console.print(show_all(book))
                console.print()
            case "add-birthday":
                console.print(add_birthday(args, book))
                console.print()
            case "show-birthday":
                console.print(show_birthday(args, book))
                console.print()
            case "birthdays":
                console.print(birthdays(args, book))
                console.print()
            case _:
                console.print("That’s not a command. That’s a cry for help.")
                console.print()

if __name__ == "__main__":
    main()