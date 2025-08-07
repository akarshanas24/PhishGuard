from model import PhishModel
from view import PhishView
from phishing_detector import PhishDetector
from utils import export_to_csv
from datetime import datetime

class PhishController:
    def __init__(self):
        self.model = PhishModel()
        self.view = PhishView()
        self.detector = PhishDetector()

    def run(self):
        while True:
            self.view.display_menu()
            choice = self.view.get_input("Enter your choice: ")

            if choice == "1":
                url = self.view.get_input("Enter URL to check: ")
                result = self.detector.is_phishing(url)
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.model.insert_record(url, "Phishing" if result else "Legitimate", now)
                self.view.show_result(url, result)

            elif choice == "2":
                self.view.show_records(self.model.get_all_records())

            elif choice == "3":
                search_term = self.view.get_input("Enter part of the stored URL to search: ")
                self.view.show_records(self.model.search_url(search_term))

            elif choice == "4":
                record_id = self.view.get_input("Enter ID to delete: ")
                if self.view.confirm_action("Are you sure you want to delete this record?"):
                    self.model.delete_record(record_id)
                    self.view.show_message("Record deleted.")
                else:
                    self.view.show_message("Deletion canceled.")

            elif choice == "5":
                self.view.show_records(self.model.get_phishing_only())

            elif choice == "6":
                data = self.model.get_all_records()
                filename = export_to_csv(data)
                self.view.show_message(f"Exported to {filename}")

            elif choice == "7":
                if self.view.confirm_action("Are you sure you want to clear ALL records?"):
                    self.model.delete_all()
                    self.view.show_message("All records deleted.")
                else:
                    self.view.show_message("Clear operation canceled.")

            elif choice == "8":
                self.view.show_message("Exiting. Stay safe!")
                self.model.close()
                break

            else:
                self.view.show_message("Invalid choice. Try again.")
