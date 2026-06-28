# formula of celcious to farhnite is = ,,,,, c/5 =f-32/9

def f_to_c(f):
    return 5*(f-32)/9

f = int(input("enter trmpreture in f: "))
c = f_to_c(f)
print (f"{round(c, 2)} °C ")