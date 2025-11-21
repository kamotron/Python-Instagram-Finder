def removeDates(filename):
    file = open(filename,"r")
    text = ""
    for line in file:
        if not line[0].isupper():
            text += line
    file.close()
    file = open(filename,"w")
    file.write(text)
    file.close()

def compare(filename1,filename2):
    file1 = open(filename1,"r")
    file2 = open(filename2,"r")
    print("Not following back: ")
    for name1 in file1:
        match = False
        file2.seek(0)
        for name2 in file2:
            if name1 == name2:
                match = True
                break
        if match == False:
            print(name1)
    file1.close()
    file2.close()            

removeDates("Followers.txt")
removeDates("Following.txt")
compare("Following.txt","Followers.txt")
