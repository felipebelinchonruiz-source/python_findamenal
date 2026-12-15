temperature = input("enter the current temperature: ")

humidity = 0.2

# idea general: crear un programa que tome decisiones de riego
# dependiendo de los factores de temperatura y humedad
if temperature > 50:
    if humidity >0 and humidity < 0.2:
        print("irrigate 1L per square meter")


money = input("enter the current money:")

taxes = 1.7

# idea general : crear un programa que tome decisiones de compra dependiendo de los factores
# dependiendo de los factores de dinero e impuestos
if money > 100:
    if taxes >1 and taxes <2:
        print("buy 1 product")
if money <= 100:
 print("do not buy any product") 
