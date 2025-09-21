def generate_list(num_qtt:int):
    with open("array_list", "w") as a:
        a.write("{")
        for i in range(num_qtt):
            a.write(str(i))
            if i < num_qtt - 1:
                a.write(",")
        a.write("}")

num_qtt = int(input("Enter the amount of numbers of the list "))

generate_list(num_qtt)

print("The archive has been created (array_list.txt)")
