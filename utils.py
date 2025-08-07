import csv

def export_to_csv(records, filename="phishing_logs.csv"):
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "URL", "Result", "Checked At"])
        writer.writerows(records)
    return filename
