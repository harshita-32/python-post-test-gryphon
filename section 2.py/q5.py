try:
    filename = input("Enter filename:")
    file = open(filename, "r")
    lines = file.readlines()
    if len(lines) == 0:
        print("File is empty!")
    else:
        print("Total lines:", len(lines))
    file.colse()
except FileNotFoundError:
    print("File does not exists!")
finally:
    print("operation complete")                

