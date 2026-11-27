contacts = [
    {"name": "James Omondi",  "phone": "0712345678", "skill": "welding",      "city": "Nairobi"},
    {"name": "Sandra Weru",   "phone": "0723456789", "skill": "tiling",       "city": "Mombasa"},
    {"name": "Patrick Njiru", "phone": "0734567890", "skill": "phone repair", "city": "Nairobi"},
    {"name": "Grace Achieng", "phone": "0745678901", "skill": "copywriting",  "city": "Kisumu"},
    {"name": "Brian Kamau",   "phone": "0756789012", "skill": "upholstery",   "city": "Nairobi"},
]

# count = 0
# for contact in contacts:
#     count += 1
#     print(f"{count}. {contact["name"]}")
#     print(f"   Phone : {contact["phone"]}")
#     print(f"   Skill : {contact["skill"]}")
#     print(f"   City : {contact["city"]}")

# for i, contact in enumerate(contacts):
#     print(f"\n{i+1}. {contact['name']}") #for loops handle iteration automatically, no need to do i+1 has for increments automatically
#     print(f"   Phone : {contact['phone']}")
#     print(f"   Skill : {contact['skill']}")
#     print(f"   City  : {contact['city']}")

    # Note on enumerate(): enumerate() gives you both the index and the item as you loop. 
    # i is the index number, contact is the dictionary. It starts at 0, 
    # so i+1 gives you numbering that starts at 1.

# lookup = input("Search by name \n")
# found = False
# for i, contact in enumerate(contacts):
#     if lookup == contact["name"]:
#         print(f"\n {i} : {contact["name"]}")
#         found = True
#         break
 #for loops handle iteration automatically, hence the else part is not necessary. this would be necessary in while loop coz we control the index

# if not found:
#     print("No contact found with name:", lookup)

# lookup2 = input("Search by city \n")
# found2 = False
# for i, contact in enumerate(contacts):
#     if lookup2 == contact["city"]:
#         print(f"\n {i} : {contact["name"]}")
#         found2 = True

# if not found2:
#     print("No contact found with name:", lookup2)

newname = input("Enter name")
phone = input("Enter phone")
skill = input("enter skill")
city = input("enter city")

new_contact = {
    "name": {newname},
    "phone": {phone},
    "skill": {skill},
    "city": {city}
}

contacts.append(new_contact)
print(contacts)