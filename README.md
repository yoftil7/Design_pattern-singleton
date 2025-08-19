## Singleton Logger

A simple demonstration of the Singleton design pattern in Python, implemented as a logging utility.
This project is meant as a learning exercise in software design patterns and Python project structure.

## Features

Ensures only one Logger instance exists across the application.

Thread-safe logging (extendable for real-world use).

Simple log() method to write messages.

## Project Structure

singleton_logger/
│── app.py # Example usage of the Logger
│── logger.py # Singleton Logger implementation
tests/
│── test_logger.py # Unit tests for the Logger
pytest.ini # Pytest configuration

## Installation

Clone the repository:
git clone https://github.com/yoftil7/singleton_logger.git
cd singleton_logger

pip install -r requirements.txt

## Usage

Run the app to see the logger in action: python3 app.py

## Running Tests

Tests are written with pytest. Run them with: pytest -v

## License

This project is for educational purposes. You are free to use and modify it.
