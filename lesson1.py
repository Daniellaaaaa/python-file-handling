quote=input("Enter a quote: ")
file_name=input("Enter name of your file: ")
file_name=file_name+".txt"

file=open(file_name, "a")
file_content=file.write(quote)

print(file_content)

# print(file_name)