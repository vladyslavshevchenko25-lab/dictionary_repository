phonebook = []

while True:
    command = input()
    if command == "exit":
        break
    elif command == "add":
        name = input("Введіть ім'я: ")
        phone = input("Введіть номер телефону: ")
        phonebook.append({"name": name, "phone": phone})
    elif command == "delete":
        id = int(input("Введіть ID користувачів: "))
        phonebook.pop(id)
    elif command == "search":
        name = input("Введіть ім'я шуканого користувача: ")
        for person in phonebook:
            if person["name"] == name:
                print(f"Користувач {person['name']} - {person['phone']}")
                break
            else:
                print("Користувача не знайдено")
    elif command == "show":
        for person in phonebook:
            print(person["name"], person["phone"])
