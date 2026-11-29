import json

#import and display json file
with open("json.txt", "r", encoding="utf-8") as file:
    data = json.load(file)
print(json.dumps(data, indent=4))

#create list of titles
title_list = []
for book in data:
    for value in book.values():
        break
    title_list.append(value)

#use list of titles to search for book information
user_search = input("Enter book title: ")
while user_search not in title_list:
        print("error: title not found.")
        user_search = input("Enter book title: ")
for i in range(len(title_list)):
    if user_search in title_list[i]:
        print(data[i])
            


