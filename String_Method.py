#                                       String capital, upper, lower
# name = "granth gaur & lakshay gaur"
# print(name.capitalize())
# print(name.upper())
# print(name.lower())

#                                             Casefold()

# convert in lowercase so fast then normal lower(). also convert language as well.

# oma = "Wie geht es dir"
#print(oma.casefold())       #convert a string in lower case.

#                                              Center
# it place the given value in center with their spefic width and fill_char="".

# Name = "hariom gaur"
# print(Name.center(50))
# print(Name.center(40, "_"))

#                                          String.count
# counts a character or word how many times appear in the string.

#   string.count(substring, start=0, end=len(string))

# string = "this is basic pythion program here we found some specail words."
#print(string.count("i",6))

# print(string.count('a', 6, 10))

#                                           String.encode

# Name = "123,Hariom Gaur"
# print(Name.encode()) # default value me bss b'Hariom Guar' output hoga.

# sar = Name.encode("utf-8")
# war = Name.encode("ascii")
# print(sar)
# print(war)

#                                           String.endswith()
# to check this variable text is end with particular value or not.

# hoora = "haromo"
# print(hoora.endswith("o"))


#                                          string.expendstabs()
# to entered space in between text/paragraph as per your requirement.

# hello = "This is python \t programming language."
# print(hello.expandtabs(40))    //given values in brackets define how much space you require in between text.

#                                              String.find()

# it will return the index number of particular value that will be passed by the user. If given value is not found
# NOTE: in the paragraph then it will return -1.


# para = "this is python programming"
# print(para.find("py"))
# print(para.find('of'))

#                                                String.format()
#   to pass the values in the string.

# name = 'Hariom'
# sub = 'Hindi'
# print(f"my name is {name} Gaur and i have {sub} subject")

# this = 'hariom'
# ra = this.capitalize()
# print(this.upper())
# print(ra)

# print(ra)
# print(this)

#                                               String.format_map()
# Format placeholder using dictionary values as like map.

# sara = {
#     "name": "Hairom",
#     "class": "Data Sci",
#     "Roll_no:" : 112
# }
# print("My name is {name} and studying {class}".format_map(sara))
# # print(sara)

#                                               string.index()

# it return the index number of values that is passed by user. if not found return error.

# desh = "hello world python is here...."
# print(desh.index('r'))
# print(desh.index('q'))


#                                                String.isalnum()
# is check in your given string there aphabate, numarical, character is available or not. It will not allow space or specail character.
# if special character or space found in string it will return false.
# String.isalnum() always return  result in TURE & FALSE.

# 1. is - check
# 2. al = alphabate
# 3. num = numarical

# hello = "Pythonclass121234"
# pr = hello.isalnum()
# print(pr)

#                                          string.isalpha()
# here is check in values should be only character values special character or space and num value is strictly not allowed.
# rom ="hariomgaur"
# print(rom.isalpha(4))

#                                         String.isdecimal()

# It will check whereas only (0-9) decimal should be there. If there is found a single dot or space charcter or anyting else except number.
# it will return false. NOTE: nubmer value should be passed in quotes as well else throw error.

# hello = "1231414"
# hoal = " ram shayam"
# hola = '1ethics'
# print(hoal.isdecimal())
# print(hola.isdecimal())
# print(hello.isdecimal())

#                                           String.isdigit()
# It will return ture if all the character are integer format. but all integer number should be provided in quotes.

# he= '2325'
# print(he.isdigit())
# hele = '23hg'
# print(hele.isdigit())

#                                         String.isidentifier()
# working just like variable declaration. here isidentifier check the variable values are starts with same like variable declaration.

# pyth = "1hariomgaur" # invalid by identifier return false.
# print(pyth.isidentifier())
# pthi = "Hello_world"  # if I remove the underscore then it will return again False.
# print(pthi.isidentifier())

#                                        String.islower()
# islower() variable check values should be in lower() like hariom is it good to go. here number underscore doesn't effect.

# name = "Hariom"
# name1 = "1aafa;ga;"
# print(name.islower())
# print(name1.islower())

#                                        String.isnumaric()

#just checking the numarical value.
# b = '84394694'
# c = "132525AC23"
# print(b.isnumeric())
# print(c.isnumeric())

#                                       String.isprintable()
# It will indicate that if \n \t \b used in between paragraph. So .isprintable() tells us which is printable or not.
#always throw result in True False.
# Tu = 'hariom gaur \n rahul gaur'
# print(Tu.isprintable())
# mu = 'hello sir this si python class'
# print(mu.isprintable())

#                                       String.isspace()
# It return only when whitespace is availabe in the string. if not throw false else true.

# A = 'This is       python code.'
# print(A.isspace())
# B = "Hello sardar ji kaise ho?"
# print(B.isspace())
# c = " "
# d = "\t"
# print(c.isspace())
# print(d.isspace())

#                                   String.istitle()
# It will work on Captalize() method. just each word should be start with capital letter then it will throw True result else false.

# ram = "This Python Programming Class"
# print(ram.istitle())
# sha = "THIS IS PROPER CAPITALIZE ROASTED"
# print(sha.istitle())

#                                   String.isupper()
# It just return Ture when string should be in uppercase else throw False.
# number = "RAM IS GOOD BOY"
# rahul = "Rahul lived in faridabad."
# print(number.isupper())
# print(rahul.isupper())

#                                   String.saprator.join()
# It will join the list string values together with the help of join() builtin function.
# this = ['my','name','is','hariom','gaur','from','faridabad.']
# print(" ".join(this))

#                                      String.ljsut()
# Return left align space or any given char and special character.
# name = "Hariom"
# print(name.ljust(4))
# print(name.ljust(15),"₹")

#                                       String.lower()
# return in bool is string is lower then output is True else False.

# Men = "THIS IS PYTHON LEARNING CLASSS"
# print(Men.islower())
# men = "this is pyton learning classs"
# print(men.islower())

#                                        String.lstrip()
# it will remove all the left side space those are provided in left side intentionally or unintentionally.

# He = "             Satish is good trainer."
# P = "               \t How can i believe."
# print(He.lstrip())
# print(P.lstrip())

#                                    String.maketrans()
# here create a tranlate talbe for translate. It can remove or replace using dictionary mapping.
# table = str.maketrans("Gaour","Saira")
# text = "This is Hariom Gaur"
# result = text.translate(table)
# print(result)

# NEED TO UNDERSTAND THIS MAKETRANS()

#                                    String.partition()
# Spit the strings into 3 parts. 1st one is be seprator, 2nd Saprator, 3rd one is after saprator.
# email = "hariomgaur70@gmail.com"
# surname = "kapilgaur#sharma_jiparker.com"
# print(email.partition("@"))
# print(surname.partition("_"))

#                                String.removeprefix()
# Remove given prefix is start with

# name = "Mr. Rahul Gaur"
# teacher = "Prof. Kanwal Garg"
# print(teacher.removeprefix("Prof"))
# print(name.removeprefix("Mr."))


#                                   String.removesuffix()
# Remove given suffix is ends with string.

# print(teacher.removesuffix("Garg"))
# print(name.removesuffix("Gaur"))

#                                    String.replace()
# Replace in string word with another word.

# quote = "My name is Hariom Gaur"
# print(quote.replace("Gaur","Sharma"))
# jan = " This is december"
# print(jan.replace("december","January"))

#                                    String.rfind()
#It will return the last index number as a return value. If not able to found print -1.

# Hel = "hello python master"
# print(Hel.rfind("he"))     # rfinds means finds from right one. here if any words occur two times then we will take 2nd one.

#                                String.rindex()
# Totally same just like rfind() here if anything is not found it will throw error on the place of -1 like rfind.
# print(Hel.rindex("coach"))

#                               String.rjust()
# Totally same just like ljsut() here we fill character or space in right side.

# NA = "Python course in ₹50,000/-."
# print(NA.rjust(30,"-"))

#                           String.rpartition()
# Spits into 3 parts using last occurance.

# my = "this, my # text and also, free %  mind, text &  that, helpfull - to @ all of, you."
# print(my.rpartition(','))

#                                String.rsplit()
# var = "apple, orange, papaya, grapes"
# # print(var.rsplit())
# print(var.rsplit(",",3))

#NOTE: NEED TO UNDERSTNAD.

#                                String.rstip()
# remove whitespace or given any special charcter from the right side of string.
# har = "parveen sharma-----------------"
# print(har.rsplit())
# print(har.rsplit("-"))

#                                   Strin.Split()
# convert entire stirng into list format.

# mobile = "this phone has python generated apps."
# print(mobile.split())

#                                   String.splitlines()

#Split the string into lines and return result into list format.
# th = "Python \n has good \n programming \n language."
# print(th.splitlines())

#                                    String.startswith()

#check string starts with given prefix letter or words.

# name = "Hariom Gaur"
# print(name.startswith("a"))

#                                        String.strip()

#Remove the space from the both side.

# Hell = "       Hello sir good morning     "
# print(Hell.strip())

#                                       String.swapcase()

#It will convert lower case to upper case and upper case to lowercase.

# val = "Hello Hariom bhai"
# print(val.swapcase())

# var = "hariom gaur form faridabad"
# print(var.swapcase())

#                                           String.title()

#Convert the each word of string in uppercase. we can say in capitalize format.

# name = "this is pythone course here we learn lots of technology for grooming future"
# print(name.title())

#                                          String.upper()
#Conver the entire string into uppercase.

# mob = " this is delhi, heart of india"
# print(mob.upper())

#                                          String.zfill()

# Add zero at the beginning of the string until text is come.

# van = '3'
# print(van.zfill(4))

# var = '32324'
# print(var.zfill(6))