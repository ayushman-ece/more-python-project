with open('file.txt','r') as f:
    print(type(f))

    # Mp to 10 bit then read te value 

    f.seek(10)
    

    # Read the next 5 bytes
    print(f.tell())  # it will tell you where the leterss are seek
    data = f.read(5)
    print(data)