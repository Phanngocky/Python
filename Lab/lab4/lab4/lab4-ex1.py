# lab 4 - exercise 1
##Write a Python program to extract the filename and the folder information from a Windows filepath. For example, for the filepath
##C:\Program\Python\lab2\test.py
##the filename is test.py and the folder information is C:\Program\Python\lab2. This is a sample log of the execution of the program (user input is in bold and underlined):
##
##file path: C:\Foo\Bar\Gee\test.doc
##test.doc
##C:\Foo\Bar\Gee
##Write two versions of your program, one using lists and one using strings only.
##
##Useful functions: input,  print, split, join,  rfind
##filepath = input("file path: ")

l = filepath.split("\\")
print(l[-1])
print("\\".join(l[:-1]))

i = filepath.rfind("\\");
print(filepath[i+1:])
print(filepath[:i])
