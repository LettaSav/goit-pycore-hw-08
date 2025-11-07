from collections import UserDict
from datetime import datetime, timedelta
from prompt_toolkit.completion import Completer, Completion
from prompt_toolkit import PromptSession

session = PromptSession()

# Base class for all fields in a contact record
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


# Represents a contact's name; inherits from Field
class Name(Field):
    def __init__(self, value):
        self.value = value


# Represents a phone number with validation: must be exactly 10 digits
class Phone(Field):
    def __init__(self, value):
            if not value.isdigit() or len(value) != 10:
                raise ValueError("Phone number must be 10 digits.")
            self.value = value


class Birthday(Field):
    def __init__(self, value):
        try:
            date_obj = datetime.strptime(value, "%d.%m.%Y").date()
            super().__init__(date_obj)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")


class Record:
    def __init__(self, name):
        self.name = Name(name)      # Store the contact's name as a Name object
# Initialize an empty list to hold Phone objects
        self.birthday = None
        self.phones = []

    def add_phone(self, phone_number):
#Add a new phone number to the contact after validating it.
        self.phones.append(Phone(phone_number))

    def remove_phone(self, phone_number):
#Remove a phone number from the contact if it exists.
        for phone in self.phones:
            if phone.value == phone_number:
                self.phones.remove(phone)
                return

    def edit_phone(self, old_phone, new_phone):
        # Check if the old phone number exists in the contact
        old_exists = any(phone.value == old_phone for phone in self.phones)
        if not old_exists:
            raise ValueError(f"Phone {old_phone} not found.")
        # Validate the new phone number by creating a Phone instance
        new_phone_obj = Phone(new_phone)
        # Update the old phone number with the new one
        for phone in self.phones:
            if phone.value == old_phone:
                phone.value = new_phone_obj.value
                return

    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None   # Return None only after checking all phones

    def add_birthday(self, birthday_date):
#Add a birthday date to the contact after validating it.
        self.birthday = Birthday(birthday_date)

    def __str__(self):
        birthday_str = self.birthday.value.strftime("%d.%m.%Y") if self.birthday else "N/A"
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}, birthday: {birthday_str}"


# Represents an address book that stores multiple contact records
class AddressBook(UserDict):
# Add a new record to the address book
    def add_record(self, record: Record):
        self.data[record.name.value] = record

# Find a record by contact name
    def find(self, name):
        return self.data.get(name)

# Delete a record by contact name
    def delete(self, name):
        if name in self.data:
            del self.data[name]

# Get upcoming birthdays within the next 7 days
    def get_upcoming_birthdays(self):
        today = datetime.today().date()
        upcoming_birthdays = []
    # Iterate through all records to find upcoming birthdays
        for record in self.data.values():
            if record.birthday is None:
                continue
            birthday = record.birthday.value
            birthday_this_year = birthday.replace(year=today.year)
    # Default congratulation date is the birthday this year
            if birthday_this_year < today:
                birthday_this_year = birthday_this_year.replace(year=today.year + 1)

            days_until_birthday = (birthday_this_year - today).days

            if 0 <= days_until_birthday <= 7:
                congratulation_date = birthday_this_year

            if congratulation_date.weekday() == 5:  # Saturday
                congratulation_date += timedelta(days=2)
            elif congratulation_date.weekday() == 6:  # Sunday
                congratulation_date += timedelta(days=1)

    # Add to the list of upcoming birthdays
            upcoming_birthdays.append({
                "name": record.name.value,
                "congratulation_date": congratulation_date.strftime("%d.%m.%Y")
            })
        return upcoming_birthdays
    
class HintCompleter(Completer):
    def __init__(self, commands):
        self.commands = commands

    def get_completions(self, document, complete_event):
        text = document.text_before_cursor.lower()
        for command in self.commands:
            if command.startswith(text):
                yield Completion(command, start_position=-len(document.text_before_cursor))

completer = HintCompleter(commands=[
        "hello", "add", "change", "phone", "add-birthday", "show-birthday", "birthdays", "all", "exit", "close"])