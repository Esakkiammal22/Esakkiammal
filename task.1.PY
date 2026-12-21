import pandas as pd

file = "employee.xlsx"

data = {
    "ID": list(range(1, 21)),

    "Name": [
        "Arun", "Kumar", "Ravi", "Mani", "Priya",
        "Divya", "Vijay", "Kavya", "Suresh", "Meena",
        "Ajith", "Naveen", "Ram", "Keerthi", "Bala",
        "Deepa", "Hari", "Siva", "Anu", "Raj"
    ],

    "Age": [
        22, 23, 24, 25, 21,
        22, 26, 23, 27, 24,
        25, 22, 28, 23, 26,
        21, 24, 25, 22, 27
    ],

    "Salary": [
        15000, 18000, 20000, 16000, 17000,
        19000, 22000, 18000, 21000, 16000,
        20000, 23000, 25000, 17000, 19000,
        16000, 22000, 24000, 18000, 21000
    ]
}

import os 
if not os.path.exists(file):
    df=pd.DataFrame(data)
    df.to_excel(file,index=False)


while True:

    print("\n1.View  2.Insert  3.Delete  4.Update  5.Exit")

    choice = input("Enter your choice: ")

    df = pd.read_excel(file)

    # VIEW
    if choice == "1":

        print("\n1.View All")
        print("2.View Single")

        ch = input("Enter Choice: ")

        if ch == "1":
            print(df)

        elif ch == "2":

            id = int(input("Enter ID: "))

            result = df[df["ID"] == id]

            if not result.empty:
                print(result)
            else:
                print("ID not found!")

        else:
            print("Invalid Choice!")

    # INSERT
    elif choice == "2":

        id = int(input("Enter ID: "))

        if id in df["ID"].values:
            print("ID already exists!")

        else:

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            salary = int(input("Enter Salary: "))

            new = pd.DataFrame([[id, name, age, salary]],
                columns=["ID", "Name", "Age", "Salary"])

            df = pd.concat([df, new], ignore_index=True)

            df.to_excel(file, index=False)

            print("Inserted successfully!")

    # DELETE
    elif choice == "3":

        id = int(input("Enter ID to delete: "))

        if id in df["ID"].values:

            df = df[df["ID"] != id]

            df.to_excel(file, index=False)

            print("Deleted successfully!")

        else:
            print("ID not found!")

    # UPDATE
    elif choice == "4":

        id = int(input("Enter ID to update: "))

        if id in df["ID"].values:

            print("\nWhat do you want to update?")
            print("1.Name")
            print("2.Age")
            print("3.Salary")

            ch = input("Enter Choice: ")

            if ch == "1":

                name = input("Enter New Name: ")

                df.loc[df["ID"] == id, "Name"] = name

                df.to_excel(file, index=False)

                print("Name updated successfully!")

            elif ch == "2":

                age = int(input("Enter New Age: "))

                df.loc[df["ID"] == id, "Age"] = age

                df.to_excel(file, index=False)

                print("Age updated successfully!")

            elif ch == "3":

                salary = int(input("Enter New Salary: "))

                df.loc[df["ID"] == id, "Salary"] = salary

                df.to_excel(file, index=False)

                print("Salary updated successfully!")

            else:
                print("Invalid Choice!")

        else:
            print("ID not found!")

    # EXIT
    elif choice == "5":

        print("Program Exit!")
        break

    else:
        print("Invalid choice!")