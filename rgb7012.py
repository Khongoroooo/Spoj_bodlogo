#Өгөгдсөн секундыг цаг минут секунд болго.
s = int(input())
minut = s//60%60
time = s//3600
sec = s % 60


print (time, minut, sec)
