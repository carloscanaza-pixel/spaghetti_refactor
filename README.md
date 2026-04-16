# Spaghetti Code Refactoring Project

## Overview
This project demonstrates the process of taking legacy "spaghetti code" and refactoring it into a clean, maintainable, and modular application using modern Python best practices and SOLID principles.

## Features
- **User Authentication**: Simple login system using an `AuthService`.
- **Data Persistence**: Uses `DataManager` to store and load data from a structured `data.json` file.
- **Action Handling**: Business logic for adding and displaying items is encapsulated in `ActionHandler`.
- **SOLID Compliance**:
  - **Single Responsibility**: Each class has one job.
  - **Modular Design**: Easy to test and extend.
  - **No Global State**: Variables are properly scoped within classes.

## Getting Started

### Prerequisites
- Python 3.x

### Running the Application
To run the original (un-refactored) version:
```powershell
python process_data.py
```

To run the clean, refactored version:
```powershell
python process_data_refactored.py
```

## Credentials
- **Username**: `admin`
- **Password**: `12345`
