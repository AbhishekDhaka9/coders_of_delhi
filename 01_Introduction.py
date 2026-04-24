import json
def load_json(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data

def save_json(data, file_path):
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=4)

# Write a function to display users and their connections
def display_users(data):
    print("Users and their connections:")
    for user in data['users']:
        print(f"ID:{user['id']} - {user['name']} is friends with: {user['friends']} and liked pages are {user['liked_pages']}")
    print("\nPages Information")
    for page in data['pages']:
        print(f"{page['id']}: {page['name']}")

data = load_json("data.json")
display_users(data) 
