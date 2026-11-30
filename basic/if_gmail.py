gmail = input("Enter your gmail: ")
index_1 = gmail.index("@")
index_2 = gmail.index(".")

if "@" in gmail and "." in gmail :
    print ("gmail exist")
elif index_1 < index_2 :
    print ("gmail exist")

else :
    print ("gmail does not exist")