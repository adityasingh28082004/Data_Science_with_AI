# University Management System

A Python-based University Management System developed to practice and demonstrate Object-Oriented Programming (OOP) concepts through a practical project.

## Project Overview

This project simulates basic university operations, including student registration, faculty management, course creation, student enrollment, and fee payment tracking.

It also contains separate Python files demonstrating important OOP concepts.

## Features

- Student management
- Faculty management
- University management
- Course creation and enrollment
- Fee payment using UPI and Card
- Paid and pending fee tracking
- Custom exception handling
- Multiple inheritance and polymorphism demonstrations

## OOP Concepts Implemented

- Classes and Objects
- Constructors and `self`
- Inheritance
- Multilevel, Multiple and Hierarchical Inheritance
- Method Overriding
- Polymorphism
- Encapsulation
- Abstraction
- Class Methods and Static Methods
- Association, Aggregation and Composition
- Magic Methods (Dunder Methods)
- Duck Typing
- Exception Handling
- Custom Exceptions
- Method Resolution Order (MRO)

## Project Structure

```text
university_oops_project/
│
├── main.py
├── person.py
├── student.py
├── faculty.py
├── university.py
├── course.py
├── payment.py
├── custom_exception.py
│
├── association.py
├── aggregation.py
├── composition.py
├── postgraduate_student.py
├── research.py
├── research_student.py
├── duck_typing.py
├── dunder_practice.py
├── exception_practice.py
│
├── .gitignore
└── README.md
```

## Technologies Used

- Python 3
- Object-Oriented Programming
- Python Abstract Base Classes (`abc` module)

## How to Run

1. Install Python 3 on your system.
2. Clone or download this repository.
3. Open the project folder in VS Code or a terminal.
4. Run the following command:

```bash
python main.py
```

## Payment System

The project demonstrates abstraction and polymorphism through two payment methods:

- UPI Payment
- Card Payment

Both payment classes implement the common abstract `Payment` interface.

## Learning Objective

The main objective of this project is to strengthen Python OOP fundamentals by implementing concepts in a practical University Management System.

## Author

Developed as a Python OOP learning and portfolio project.
