import pickle
from src.classes import AddressBook, Record, Name, Phone, Birthday
from rich.table import Table

def save_data(book, filename="addressbook.pkl"):
        with open(filename, "wb") as f:
            pickle.dump(book, f)
    
def load_data(filename="addressbook.pkl"):
        try:
            with open(filename, "rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            return AddressBook() 

def parse_input(user_input):
    # Split input into words after trimming whitespace
    parts = user_input.strip().split()
    if not parts:
        # Return empty command and args if input is blank
        return "", []
    # First word = command (case-insensitive)
    cmd = parts[0].lower()
    args = parts[1:]
    return cmd, args

# Decorator to handle input errors for command functions
def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return f"❌ [bold red]Let me stop you right there: [/bold red]{e}"
        except KeyError:
            return "❌ [bold red]Nope. Not in my book. Not in my heart. Not anywhere.[/bold red]"
        except IndexError:
            return "❌ [bold red] Arguments missing. Just like your effort. [/bold red]"
        except Exception as e:
            return f"❌ [bold red] An unknown error occurred. Probably your fault.: [/bold red]{e}"
    return inner


@input_error
def add_contact(args, book: AddressBook):
    # Ensure at least name is provided
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = f"Wow. You added [bold cyan]'{name}'[/bold cyan]. Groundbreaking stuff."
        # Add phone number if provided
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args, book):
    # Ensure name, old phone, and new phone are provided
    if len(args) < 3:
        raise ValueError("Need: name, old_phone, new_phone")
    name, old_phone, new_phone = args
    record = book.find(name)
    # Ensure the contact exists
    if record is None:
        raise KeyError
    record.edit_phone(old_phone, new_phone)
    return "Phone updated."


@input_error
def show_phone(args, book):
    name = args[0]
    record = book.find(name)
    if record is None:
        return f"Wow, [bold cyan]'{name}'[/bold cyan]? Never heard of them. Maybe check your imaginary contacts."
    # Return stored phone number
    return f"Here's [bold cyan]{name}'s[/bold cyan] number(s): {'; '.join(p.value for p in record.phones)}\nTry not to spam them."


@input_error
def add_birthday(args, book):
    # Ensure name and birthday are provided
    if len(args) < 2:
        raise ValueError("Give me name and birthday. Even my goldfish has better planning.")
    name, birthday_str = args
    record = book.find(name)
    if record is None:
        raise KeyError("Contact not found. But hey, fake friends don’t count.")
    record.add_birthday(birthday_str)
    return  f"Added birthday for [bold cyan]{name}[/bold cyan]. Try to remember it this year.😏"


@input_error
def show_all(book):
    if not book.data:
        return "Your contact list is as empty as my hope for your social life."
      
    table = Table(
        title="[bold cyan]📇 All Contacts[/bold cyan]",
        title_style="bold cyan",
        show_header=True,
        header_style="bold green",
        border_style="blue"
    )
    table.add_column("Name", style="bold green", no_wrap=True)
    table.add_column("Phones", style="magenta")
    table.add_column("Birthday", style="yellow")

    for record in book.data.values():
        phones = "; ".join(p.value for p in record.phones) if record.phones else "—"
        birthday = record.birthday.value.strftime("%d.%m.%Y") if record.birthday else "—"
        table.add_row(record.name.value, phones, birthday)
    
    # Return the table object (not a string!)
    return table


@input_error
def show_birthday(args, book):
    if not args:
        raise IndexError
    name = args[0]
    record = book.find(name)
    if record is None or record.birthday is None:
        return f"No birthday set for [bold cyan]{name}[/bold cyan]."
    return f"[bold cyan]{name}'s[/bold cyan] birthday is [bold yellow]{record.birthday.value.strftime('%d.%m.%Y')}[/bold yellow]. Mark your calendar... or don’t. I’m not your mom."


@input_error
def birthdays(args, book):
    # Get upcoming birthdays
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No birthdays soon. Guess nobody likes you this week."
    table = Table(
        title="[bold magenta]🎂 Upcoming Birthdays[/bold magenta]",
        title_style="bold magenta",
        show_header=True,
        header_style="bold yellow",
        border_style="magenta"
    )
    table.add_column("Name", style="green")
    table.add_column("Congratulation Date", style="cyan")

    for item in upcoming:
        table.add_row(item["name"], item["congratulation_date"])
    
    return table
