import json
import tkinter

#import and display json file
with open("final.txt", "r", encoding="utf-8") as file:
    data = json.load(file)
print(json.dumps(data, indent=4))

#create list of designs
design_list = []
for design in data:
    for value in design.values():
        break
    design_list.append(value)

#use list of designs to look up design information
user_search = input("Enter Design ID: ")
while user_search not in design_list:
        print("error: design not found.")
        user_search = input("Enter Design ID: ")
for i in range(len(design_list)):
    if user_search in design_list[i]:
        design_info = data[i]

#create variables for each row
design_ID_item, design_ID_value = list(design_info.items())[0]
design_ID = design_ID_item + ": " + design_ID_value
sales_item, sales_value = list(design_info.items())[1]
sales = sales_item + ": " + sales_value
customer_item, customer_value = list(design_info.items())[2]
customer = customer_item + ": " + customer_value
designer_item, designer_value = list(design_info.items())[3]
designer = designer_item + ": " + designer_value
design_item, design_value = list(design_info.items())[4]
design = design_item + ": " + design_value
project_manager_item, project_manager_value = list(design_info.items())[5]
project_manager = project_manager_item + ": " + project_manager_value
layout_item, layout_value = list(design_info.items())[6]
layout = layout_item + ": " + layout_value

#root window for tkinter
window = tkinter.Tk()
window.title("Design ID Search")
frame = tkinter.Frame(window)
frame.pack()

#nested frame for formatting
result_frame = tkinter.LabelFrame(frame, text="Package Information")
result_frame.grid(row=0, column=0, padx=20, pady=20)

#labels showing results
design_ID_label = tkinter.Label(result_frame, text=f"{design_ID}")
design_ID_label.grid(row=0, column=0, padx=20, sticky="w")
sales_label = tkinter.Label(result_frame, text=f"{sales}")
sales_label.grid(row=1, column=0, padx=20, sticky="w")
customer_label = tkinter.Label(result_frame, text=f"{customer}")
customer_label.grid(row=2, column=0, padx=20, sticky="w")
designer_label = tkinter.Label(result_frame, text=f"{designer}")
designer_label.grid(row=3, column=0, padx=20, sticky="w")
design_label = tkinter.Label(result_frame, text=f"{design}")
design_label.grid(row=4, column=0, padx=20, sticky="w")
project_manager_label = tkinter.Label(result_frame, text=f"{project_manager}")
project_manager_label.grid(row=5, column=0, padx=20, sticky="w")
layout_label = tkinter.Label(result_frame, text=f"{layout}")
layout_label.grid(row=6, column=0, padx=20, sticky="w")

window.mainloop()
