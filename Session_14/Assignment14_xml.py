import xml.etree.ElementTree as ET

#import and display xml file
tree = ET.parse("xml.txt").getroot()
ET.indent(tree, space=" ")
print(ET.tostring(tree, encoding="unicode"))

#create list of titles
title_list = []
for book in tree.findall("book"):
    title = book.find("title").text
    title_list.append(title)

#use list of titles to search for book information
user_search = input("Enter book title: ")
while user_search not in title_list:
        print("error: title not found.")
        user_search = input("Enter book title: ")
for i in range(len(title_list)):
    if user_search in title_list[i]:
        found_book = tree.findall("book")[i]
        print(ET.tostring(tree.findall("book")[i], encoding="unicode").strip())



