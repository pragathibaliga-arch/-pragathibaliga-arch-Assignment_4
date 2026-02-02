# Write a Python program that:
# 1.   Opens and reads a text file named sample.txt.
# 2.   Prints its content line by line.
# 3.   Handles errors gracefully if the file does not exist.
'''
with open('sample.txt','wt') as f:
    f.write('This is a sample text file\n')
    f.write('It contains multiple lines')
'''
try:
    print('Reading the file content:')
    with open('sample.txt', 'rt') as f:
        Line1=f.readline()
        Line2=f.readline()
        print(f'Line1:{Line1.strip()} \nLine2:{Line2}')

except FileNotFoundError:
    print("Error:The file 'sample.txt' was not found")






