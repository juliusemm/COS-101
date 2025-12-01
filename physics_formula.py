print("Physics Formula Calculator")
print("1.Speed")
print("2.Momentum")
print("3.Force")
print("4.Work")
print("5.Impulse")

try:
    choice = int(input("Pick a formula (1-5): "))

    if choice == 1:
        distance=float(input("Distance given(m): "))
        time=float(input("Time taken(s): "))
        result=distance/time
        print(f"Speed = {result} N")

    elif choice == 2:
        mass=float(input("Mass given(kg): "))
        distance = float(input("Distance given(m): "))
        time = float(input("Time taken(s): "))
        if time != 0:
            result=mass*distance/time
            print(f"Momentum={result} Kgm/s")
        else:
            print("Time cannot be zero")

    elif choice == 3:
        mass = float(input("Mass given(kg): "))
        acceleration = float(input("Acceleration given(m/s^2): "))
        result=mass*acceleration
        print(f"force={result} N")

    elif choice == 4:
        mass = float(input("Mass given(kg): "))
        acceleration = float(input("Acceleration given(m/s^2): "))
        distance=float(input("Distance given(m): "))
        result=mass*acceleration*distance
        print(f"work {result} J")

    elif choice == 5:
        mass = float(input("Mass given(kg): "))
        acceleration = float(input("Acceleration given(m/s^2): "))
        time=float(input("Time taken(s): "))
        if time != 0:
         result=mass*acceleration*time
         print(f"Impluse{result} Ns")
        else:
            print("Time cannot be zero.")

    else:
        print("Invalid choice. Try Again.")

except:
    print("Invalid input. Try again.")