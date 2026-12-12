import json

with open("api_response.json", "r", encoding="utf-8") as file:
    response_data = json.load(file)

student = response_data["data"]["student"]
applications = response_data["data"]["applications"]
accepted_count = 0
pending_count = 0

print(f"Student Name : {student['name']}")
print(f"Country : {student['country']}")
print(f"Total Applications : {len(applications)}")
print(f"First University : {applications[0]['university']}")
for application in applications:
    status = application["status"].strip().lower()
    if status == "accepted":
        print(f"Accepted University : {application['university']}")
        accepted_count += 1

    elif status == "pending":
        pending_count += 1

print(f"Accepted Applications: {accepted_count}")
print(f"Pending Applications: {pending_count}")