# WoW Profit Tracker

## About the project

WoW Profit Tracker is a command-line Python application designed to help World of Warcraft players track crafting costs, sales and profits across different professions.

The application uses SQLite to store information and represents monetary values in copper to avoid floating-point rounding errors.

## Development status

This project is currently under development as part of the Programming in Python course at VIVES.

The Python package and SQLite database structure have been created. Craft management, transaction recording, profit reporting and CSV export are being developed.

## Installation

Create a virtual environment:

    python -m venv .venv

Activate the virtual environment:

    .venv\Scripts\Activate.ps1

Install the required dependencies:

    python -m pip install -r requirements.txt

## Configuration

Create the local settings file from the example:

    Copy-Item settings.example.json settings.json

The settings file specifies the database filename.

## Database

The planned permanent database is `wow_profit_tracker.db`, located in the project folder.

The database schema contains two related tables: `crafts` and `transactions`.

## Running the application

    python main.py

The current development version runs a database initialization test. The interactive menu and permanent database configuration are not yet completed.

## Testing

Automated tests will be added during Week 10.
