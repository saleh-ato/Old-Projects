import binascii
def File_To_CRC32(FileName):
    buf=open(FileName, 'rb').read()
    buf=(binascii.crc32(buf) & 0xFFFFFFFF)
    return "%08X" % buf
FileName="flask admin.mp4"
FileName2="Jadi Git.mp4"
print(File_To_CRC32(FileName))
print("_____________")
print(File_To_CRC32(FileName2))