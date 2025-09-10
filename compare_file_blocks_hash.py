import hashlib
file1 = open("voice.m4a", "rb")
file2 = open("voice.mp4", "rb")
#file2 = open("data.txt", "rb")
byte1 = file1.read(1024)
byte2 = file2.read(1024)
i=1
def cmpHash(byte1, byte2):
    #hash1 = hashlib.md5()
    hash1 = hashlib.sha256()
    hash1.update(byte1)
    hash1 = hash1.hexdigest()
    #hash2 = hashlib.md5()
    hash2 = hashlib.sha256()
    hash2.update(byte2)
    hash2 = hash2.hexdigest()
    return  hash1 == hash2


while byte1 and byte2:
    #print(i,"\n")
    cmpHash(byte1,byte2)
    byte1 = file1.read(1024)
    byte2 = file2.read(1024)
    if not cmpHash(byte1,byte2):
        print('not equal between:\n------------------\n',i*1024,"kb")
        print('&\n',(i+1)*1024,"kb")
        print('------------------')
        #break
        break
    i+=1

#print(cmpHash(byte1,byte2))