# Reading a File
file = open('Leye.txt', 'r')
data = file.read()
print(data)

#Write a file
file = open('Leye.txt, 'w')
file.write("Hello Guys, Never stop Learning")

#Error Handling
try:
    with open("Ibro.txt", "r") as file:
        content= file.read()
        print(content)
except FileNOTFoundError:
    print('File Not found, Please check the filename')
