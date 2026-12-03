# user_dictionary = {
#     'username': 'schanda',
#     'name' : 'Shubham',
#     'age' : 28,
# }
# user_dictionary["Married"] = True
# # print((user_dictionary.get('Married')))
# # print(len(user_dictionary))

# # for x , y in user_dictionary.items():
# #     print(x , y)
# user_dictionary2 = user_dictionary.copy()
# user_dictionary2.pop("age")
# print(user_dictionary)
# print("---------------------------------------")
# print(user_dictionary2)

my_vehicle = {
    "model": "Ford",
    "make": "Explorer",
    "year": 2018,
    "mileage": 40000
}

for i , y in my_vehicle.items():
    print(i , y)
print("----------")

vehicle2 = my_vehicle
vehicle2['number_of_tires'] = 4
for i ,y in vehicle2.items():
    print(i , y)
