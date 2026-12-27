
# Campus Library Manager

## Project Description

This project is a simple Campus Library Management System
developed using Python and Object-Oriented Programming.

It manages three types of library items: Books, Magazines
and DVDs. Members can borrow and return items, and the
program calculates late fees according to the item type.

## Technologies Used

- Python 3.12 or later
- Object-Oriented Programming
- Abstract Base Classes
- Exception Handling

## How to Run

Run the following command:

python3 main.py

## Reflection Questions

### 1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem is an abstract class because it provides common
features for all library items. It also contains an abstract
method called late_fee() that must be implemented by its
child classes. If DVD does not implement this method, Python
will not allow us to create a DVD object and raises a TypeError.

### 2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

When we try to access item.__available directly from outside
the class, Python raises an AttributeError because the
attribute uses double underscores. We use is_available()
to check the availability safely without accessing the
private variable directly.

### 3. What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_items is a class attribute shared by all
objects of the LibraryItem class and its child classes.
It keeps track of the total number of items created.
On the other hand, self.title is an instance attribute,
so each object has its own title.
