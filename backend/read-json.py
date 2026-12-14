import json

try:
    with open("files/incident-001.json", encoding="utf-8") as file:
        data = json.load(file)

        if not isinstance(data, dict):
            print ("The JSON data must be an object empty")
        if not data:
            print ("The JSON object is empty")
        elif "id" not in data:
            print ("The id is missing")
        elif "message" not in data:
            print ("The message is missing")
        elif "file" not in data:
            print ("The file is missing")
        elif "line" not in data:
            print ("The line is missing")
        else:
            print(f"Incident: {data['id']}")
            print(f"Error: {data['message']}")
            print(f"Location: {data['file']}:{data['line']}")
            print(f"Occurrences: {data.get('occurrences', 'Unknown')}")
            print(f"Environment: {data.get('environment', 'Unknown')}")

except FileNotFoundError:
    print("The incident file was not found")
except json.JSONDecodeError:
    print("The file does not contain a valid JSON")