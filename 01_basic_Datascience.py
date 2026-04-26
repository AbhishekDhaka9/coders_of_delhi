import json
def load_data(x):
    data=json.load(open(x))
    return data
def display_data(data):
    print(" Details of Users:")
    for user in data['users']:
        print(f"User ID: {user['id']}, Name: {user['name']}, is Friends with : {user['friends']}, Like Pages: {user['liked_pages']}")
    print("\n Details of Liked Pages:")
    for page in data['pages']:
        print(f"Liked Page ID: {page['id']}, Description: {page['name']}")

def main():
    x=input("Enter the path to the JSON file: ")
    data=load_data(x)
    display_data(data)

if __name__ == "__main__":
    main()

