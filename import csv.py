import csv 
with open("C:\\Temp\\temp\\git\\vs github\\test\\milk.csv" , newline='') as file:
    data = csv.reader(file, delimiter=',')
    for row in data:
     print(' '.join(row))
  

