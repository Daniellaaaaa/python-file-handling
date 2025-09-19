import os

quote=input("Enter a quote: ")
file_name=input("Enter name of your file: ").lower().strip()
file_created=False

root, extension=os.path.splitext(file_name)
if extension == "":
    print("Please provide extension")
elif extension != ".txt":
    print("Invalid Extension")    
elif extension == ".txt" and "." not in root:
    file=open(file_name, "w")
    file_content=file.write(quote)
    file_created=True
else:
    print("Invalid rootname") 

if file_created==True:
    file=open(file_name)
    print(file.read())
    file.close()
else:
    print("No file was created")
      




# if ".txt" not in file_name[-4:]:
#     print("Invalid Extension")
# elif ".txt" in file_name[-4:] and "." not in file_name[:-4]:
#      file=open(file_name, "w")
#      file.write(quote)
#     #  file2=open(file_name, "r")
#     #  print(file2.read())  
# else:
#      print("Invalid root name")      
