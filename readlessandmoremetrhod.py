f = open('myfile1.txt','r')
i = 0
while True:
    i = i +1
    line = f.readline()
    if not line:
        break


    m1= line.split(",")[0]
    m2= line.split(",")[1]
    print(f"Marks of student {i} in math : {m1}\n")
    print(f"Marks of student {i} in sst : {m2}\n")
    print(line)

f.close()