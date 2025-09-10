import binascii
def File_To_CRC32(FileName):
    buf=open(FileName, 'rb').read()
    buf=(binascii.crc32(buf) & 0xFFFFFFFF)
    return "%08X" % buf
print("filename?")
#FileName="flask admin.mp4"
FileName=input()
print("________")
print(File_To_CRC32(FileName))
print("________")