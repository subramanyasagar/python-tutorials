#with open('README.md', mode='r', encoding='utf-8') as f:
#    print(f.read())

#with open('test_writing_file.txt', mode='w', encoding='utf-8') as f:
#    f.write("this is a test file written using python")
#    f.write('\n')
#    f.write('End of File')
'''
read(): will read the entire file in one go
read(bytes): will read number of bytes only
readline(): will read line by line
readlines(): Reads all lines and returns a list collection
'''
with open('README.md') as f:
    while True:
        line = f.readline()
        if line== '':
            break
        else:
            print(line)
