class PhishView:
    def display_menu(self):
        print("\n=== PhishGuard Advanced Console ===")
        print("1. Check URL")
        print("2. Show all checked URLs")
        print("3. Search Stored URLs")
        print("4. Delete a record")
        print("5. Show only phishing URLs")
        print("6. Export all to CSV")
        print("7. Clear all records")
        print("8. Exit")

    def get_input(self, message):
        return input(message).strip()

    def show_result(self, url, is_phishing):
        print(f"URL: {url}")
        print(f"Result: {'Phishing' if is_phishing else 'Legitimate'}")

    def show_records(self, records):
        if not records:
            print("No records found.")
        else:
            for rec in records:
                print(f"[{rec[0]}] URL: {rec[1]}, Result: {rec[2]}, Checked At: {rec[3]}")

    def confirm_action(self, message):
        return input(f"{message} (yes/no): ").lower().strip() == "yes"

    def show_message(self, msg):
        print(msg)
