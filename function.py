import wikipedia

def startsearch():
    inp = input("Enter Keyword to Search: ")
    result = wikipedia.search(inp)

    print("\nAvailable Options:")
    for i, x in enumerate(result, start=1):
        print(i, x)

    try:
        opt = int(input("Enter Your Choice: "))
        res2 = wikipedia.summary(result[opt-1], sentences=3)
        print("\nSummary:\n", res2)
    except:
        print("Invalid choice")

    menu()

def menu():
    print("\n===== WikiGenAI =====")
    print("1. Start Search")
    print("2. Exit")

    op = input("Enter Option: ")

    if op == "1":
        startsearch()
    elif op == "2":
        print("Exiting...")
    else:
        print("Invalid option")
        menu()

menu()