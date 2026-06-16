try:
    file = open("content.txt", "r")
    data = file.read()
    print(data)
    file.close()

except FileNotFoundError:
    print("File not found")