# Deccan Charters Ticket Booking System

## Project Overview
The Deccan Charters Ticket Booking System is a beginner-friendly Python project that collects passenger information, provides travel route options, calculates ticket fares and balance amounts, and generates a PDF bill.

## Features
- 🔊 Voice greeting using `pyttsx3`
- 👤 Passenger details collection
- 🚌 Multiple travel route options
- 💰 Ticket fare and payment balance calculation
- 📄 PDF bill generation using `FPDF`
- 📅 Automatic date and time recording

## Technologies Used
- Python
- `pyttsx3` – Text-to-speech functionality
- `fpdf` – PDF bill generation
- `datetime` – Date and time handling

## Available Routes
1. Coimbatore to Chennai – ₹2,000
2. Coimbatore to Bangalore – ₹2,500
3. Chennai to Bangalore – ₹1,000

## How to Run
1. Install Python on your computer.
2. Install the required libraries:

   ```bash
   pip install pyttsx3 fpdf
   ```

3. Run the Python file:

   ```bash
   python project.py
   ```

4. Enter the passenger details, select a route, and enter the amount paid.
5. The program generates a PDF bill named `bill.pdf`.

## Learning Outcomes
This project helps beginners practise Python functions, dictionaries, conditional statements, loops, user input, external libraries, and file generation.

## Future Improvements
- Add proper payment validation.
- Include passenger gender in the generated bill.
- Add a graphical user interface.
- Save booking records for future reference.

## Author
Created as a Python practice project.
