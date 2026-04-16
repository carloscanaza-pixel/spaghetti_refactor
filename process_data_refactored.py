import datetime
import json
import os
from typing import List, Dict, Optional

class AuthService:
    """Handles user authentication logic."""
    def __init__(self, credentials: Dict[str, str]):
        self._credentials = credentials

    def authenticate(self, username: str, password: str) -> bool:
        return self._credentials.get("u") == username and self._credentials.get("p") == password

class DataManager:
    """Handles data storage and persistence using JSON."""
    def __init__(self, file_path: str):
        self.file_path = file_path

    def save_data(self, data_list: List[Dict]) -> None:
        try:
            with open(self.file_path, "w") as f:
                json.dump(data_list, f, indent=4)
            print(f"Data successfully saved to {self.file_path}.")
        except IOError as e:
            print(f"Error saving data: {e}")

    def load_data(self) -> List[Dict]:
        if not os.path.exists(self.file_path):
            return []
        try:
            with open(self.file_path, "r") as f:
                return json.load(f)
        except (IOError, json.JSONDecodeError) as e:
            print(f"Error loading data: {e}")
            return []

class ActionHandler:
    """Processes business actions like adding and showing data."""
    def __init__(self, data_manager: DataManager):
        self.data_manager = data_manager
        self.items = self.data_manager.load_data()

    def add_item(self, value: str) -> None:
        if not value:
            print("Error: Value cannot be empty.")
            return
            
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        new_item = {
            'id': len(self.items) + 1,
            'val': value,
            'date': timestamp
        }
        self.items.append(new_item)
        print(f"Added item with ID {new_item['id']}.")

    def show_items(self) -> None:
        if not self.items:
            print("No items to display.")
            return
            
        print("\n--- Current Items ---")
        for item in self.items:
            print(f"ID: {item['id']} | Value: {item['val']} | Created at: {item['date']}")
        print("---------------------\n")

    def save_all(self) -> None:
        self.data_manager.save_data(self.items)

def main():
    # Configuration
    CREDENTIALS = {"u": "admin", "p": "12345"}
    DATA_FILE = "data.json"

    # Initialization
    auth_service = AuthService(CREDENTIALS)
    data_manager = DataManager(DATA_FILE)
    action_handler = ActionHandler(data_manager)

    # Simple CLI Login
    print("=== System Login ===")
    user_input = input("User: ")
    pass_input = input("Pass: ")

    if not auth_service.authenticate(user_input, pass_input):
        print("Authentication failed. Access denied.")
        return

    print("\nWelcome, admin!")
    
    # Main Command Loop
    while True:
        choice = input("\nOptions: [add], [show], [save], [exit]\nWhat would you like to do? ").lower().strip()

        if choice == "exit":
            print("Exiting application...")
            break
        elif choice == "add":
            val = input("Enter value to add: ")
            action_handler.add_item(val)
        elif choice == "show":
            action_handler.show_items()
        elif choice == "save":
            action_handler.save_all()
        else:
            print(f"Unknown command: '{choice}'")

if __name__ == "__main__":
    main()
