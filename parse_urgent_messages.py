import json
import csv
from datetime import datetime, timedelta

def json_to_csv(input_file, output_file):
    
    # Prepare the CSV header
    header = ["from", "fromName", "createdAt", "firstCheckTime", "needs119", "firstCheck", "contactMobile", "address", "firstCheckBy"]
    
    rows = []
    
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
        for entry in data:
            # Adjust createdAt time if it ends with 'Z'
            created_at = entry.get("createdAt")
            if created_at and created_at.endswith("Z"):
                dt = datetime.strptime(created_at, "%Y-%m-%dT%H:%M:%S.%fZ")
                created_at = (dt + timedelta(hours=9)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]
            
            row = {
                "from": entry.get("from"),
                "fromName": entry.get("fromName"),
                "createdAt": created_at,
                "firstCheckTime": entry.get("actions", {}).get("firstCheckTime"),
                "needs119": entry.get("actions", {}).get("needs119"),
                "firstCheck": entry.get("actions", {}).get("firstCheck"),
                "contactMobile": entry.get("contactMobile"),
                "address": entry.get("address"),
                "firstCheckBy": entry.get("actions", {}).get("firstCheckBy")
            }
            rows.append(row)
    
    # Write to CSV
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)

# Example usage
input_file = "message.json"  # Adjust this to match your file names
output_file = "message_output.csv"
json_to_csv(input_file, output_file)
print(f"CSV file has been created: {output_file}")
