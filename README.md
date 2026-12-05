# Researcher ID & Profile Generator

A simple Python project to create a clean Researcher Profile and generate a unique Researcher ID.

## What it does
This program takes user input for First Name, Last Name and Subject, cleans the data, and generates a Researcher ID.

## How it works
1. Takes input: First Name, Last Name, Subject
2. Cleans the data using Python string methods:
   - `strip()` - Removes extra spaces
   - `title()` - Converts name to proper format (e.g. priyesh -> Priyesh)
   - `upper()` - Converts subject to capital letters (e.g. geography -> GEOGRAPHY)
3. Generates Researcher ID:
   - First 3 letters of First Name + First 2 letters of Last Name + First 3 letters of Subject
   - Example: Priyesh Kushwaha + Geography = PRI-KU-GEO

## Example Output
Full Name: Priyesh Kushwaha
Research ID : PRI-KU-GEO

## Tools Used
- Python
- VS Code

## Author
Priyesh Kushwaha - IGNOU MSc Geography Research Student
