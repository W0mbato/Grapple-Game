import json

type = "type"
name = "name"
x = "x"
y = "y"

try:
    with open('edit.json', 'w') as outfile:
        data_to_write = {
            "blocks": [
                {"type": type, "name": name, "x": x, "y": y},
            ],
            "enemies": [
                {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald"},
                {"title": "1984", "author": "George Orwell"}
            ]
        }

    print("Data successfully written to categories_data.json")
except IOError as e:
    print(f"Error writing to file: {e}")