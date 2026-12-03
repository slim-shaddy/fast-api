# def my_function(name, last):
#     print(f"Hello {name} {last}")
# my_function("shub", "chanda")
# print ("----------------------------------------")
# def print_color_red():
#     color = "red"
#     print(color)
# color = "blue"
# print(color)
# print_color_red()
# print ("----------------------------------------")
# def print_numbers(highest , lowest):
#     print(highest)
#     print(lowest)
# print_numbers(highest=10, lowest=5)
# print ("----------------------------------------")

# def multiply_numbers(a , b):
#     return a*b
# solution = multiply_numbers(10, 6)
# print(solution)
# print ("----------------------------------------")
# lists = [1,2,3,4,5]
# def list_of_numbers(lists):
#     for i in lists:
#         print(i)
# list_of_numbers(lists)

def parameters(firstname, lastname , age):
    create_user_dict = {
        "firstname" : firstname,
        "lastname" : lastname,
        "age" : age,
    }
    # print (create_user_dict)
    return create_user_dict
i = parameters(firstname = "shubham", lastname = "chanda" , age = 28)
print(i)