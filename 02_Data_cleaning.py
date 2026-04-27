import json
from unicodedata import name
def clean_data(input_data):
    # Removing entries with missing name or id
    input_data['users'] = [user for user in input_data['users'] if user["name"].strip()]
    # removing duplicate friends and liked pages for each user
    for user in input_data['users']:
        user['friends'] = list(set(user['friends']))
        user['liked_pages'] = list(set(user['liked_pages']))
    return input_data

    #removing inactive users
    input_data['users']=[user for user in input_data['users'] if user['friends'] or user['liked_pages']]

    # Removing duplicate pages based on id
    unique_data = {}
    for page in input_data['pages']:
        unique_data[page['id']] = page
    input_data['pages']=list(unique_data.values())
    return input_data


def main():
    input_file = input("Enter the path to the input JSON file: ")
    input_data = json.load(open(input_file))
    data=clean_data(input_data)
    json.dump(data, open('cleaned_data.json', 'w'), indent=4)
    print("Data cleaning completed. Cleaned data saved to 'cleaned_data.json'.")


if __name__ == "__main__":
    main()
