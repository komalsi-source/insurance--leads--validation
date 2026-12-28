
import csv
from pathlib import Path

# File locations
base_folder = Path(__file__).parent
input_file = base_folder / "datasets" / "leads.csv"
output_file = base_folder / "datasets" / "invalid_leads.csv"

valid_leads = 0
invalid_leads = 0
invalid_records = []

required_fields = [
    "lead_id",
    "name",
    "age",
    "email",
    "phone_number",
    "plan_type"
]

# Read dataset
with open(input_file, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames

    for lead in reader:

        errors = []

        # Check missing information
        for field in required_fields:
            if not lead.get(field) or not lead[field].strip():
                errors.append(f"Missing {field}")

        # Check age
        try:
            age = int(lead["age"])

            if age < 18 or age > 99:
                errors.append("Invalid age")

        except (ValueError, TypeError):
            errors.append("Invalid age")

        # Check email
        email = lead["email"].strip()

        if "@" not in email:
            errors.append("Invalid email")

        # Validate lead
        if errors:
            invalid_leads += 1

            lead["error_reason"] = "; ".join(errors)
            invalid_records.append(lead)

            print(f"Lead {lead['lead_id']}: INVALID")

        else:
            valid_leads += 1
            print(f"Lead {lead['lead_id']}: VALID")


# Generate invalid leads report
with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames + ["error_reason"]
    )

    writer.writeheader()
    writer.writerows(invalid_records)


# Final summary
print("\n========== VALIDATION SUMMARY ==========")
print("Total Leads:", valid_leads + invalid_leads)
print("Valid Leads:", valid_leads)
print("Invalid Leads:", invalid_leads)
print("Report saved at:", output_file)
print("========================================")
