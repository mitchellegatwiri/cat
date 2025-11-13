print("===soil advisory system===")
phvalue=float(input("enter your soil ph value(0-14)\n"))
if 7.5<phvalue<=14:
    print("PHvalue:",phvalue)
    print("alkaline")
    print("add organic matter or sulfur,suitable for barley and cabbage")
elif 5.6 <phvalue <7.5:
    print("PH value:",phvalue)
    print("neutral")
    print("ideal for most crops as maize,beans and vegetables")
elif phvalue<6.6:
    print("PH value:",phvalue)
    print("acidic")
    print("add agricultural line,suitable for crops like potatoes and pineapples")
else:
    print("invalid soil type,the value you entered is out of the range(0-14)")

