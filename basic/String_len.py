'''city_1 = "Paris"
city_2 = "London"
print("The length of city_1 is: " , len(city_1))
print("The length of city_2 is: " , len(city_2))'''

'''price = "128$"
price_2 = price.replace("$", "ILS")
print (price_2)
print ("test end")'''

'''price = "128$"
price_1 = price.replace("$", "")
price_int = int(price_1)
price_int_update = price_int - 8
price_2 = price.replace("$", "ILS")
print (price_2)
print ("test end")'''

'''text = "The price is 28ILS including tax"
index_start = text.index("is")+3
index_end = text.index("ILS")
price_text = text[index_start:index_end]
int_price_text = int(price_text)
new_price = int_price_text + 2
print (new_price)'''

price_1 = "12$"
price_2 = "28$"
new_price_1 = price_1.replace("$", "")
new_price_2 = price_2.replace("$", "")
new_price = int(new_price_1)
new_price_2 = int(new_price_2)
print(new_price + new_price_2 , "$")