import json
def clean_data(input_file, output_file):
    with open(input_file, 'r') as f:
        data = json.load(f)

    # Removing entries with missing name or id
    cleaned_data = []
    for item in data['users']:
        if 'name' in item and item['name'] and 'id' in item and item['id']:
            cleaned_data.append(item)
    # removing entries with empty and invalid friends and liked_pages lists
    for item in data['users']:
        if 'friends' in item and 'liked_pages' in item:
            item['friends'] = [friend for friend in item['friends'] if friend]
            item['liked_pages'] = [page for page in item['liked_pages'] if page]

    # Removing duplicate entries based on id
    unique_data = {}
    for item in data['users']:
        unique_data[item['id']] = item
    cleaned_data = list(unique_data.values())

    # removing entires of duplicate pages in pages list
    unique_pages = {}
    for item in data['pages']:
        unique_pages[item['id']] = item
    cleaned_pages = list(unique_pages.values())

    with open(output_file, 'w') as f:
        json.dump(cleaned_data, f, indent=4)

def main():
    input_file = input("Enter the path to the input JSON file: ")
    output_file = input("Enter the path to the output JSON file: ") or 'cleaned_data.json'
    clean_data(input_file, output_file)

if __name__ == "__main__":
    main()
