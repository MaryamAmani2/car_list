car_list = []
color_list = []

while True :
    print("options:\n"
          "1)enter your car name:\n"
          "2)enter your car color:\n"
          "3)show the list:\n"
          "4)enter car name you want to delete:\n"
          "5)exit")
    option = input("enter your option:")
    if option == "1":
        name = input("enter your car name:")
        car_list.append(name)
    if option == "2":
       color = input("enter your car color:")
       color_list.append(color)
    if option == "3":
            print("car list:",car_list)
       
            print("color list:",color_list)    
    if option == "4":
        remove_car = input("enter car name you want to delete:")
        if remove_car in car_list:
           car_list.remove(remove_car)
        else:
           print("not found")   
    if option == "5":
        print("bye")                
        break