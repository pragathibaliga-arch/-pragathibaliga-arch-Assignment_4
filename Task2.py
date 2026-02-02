#  Write a Python program that:
# 1.   Takes user input and writes it to a file named output.txt.
# 2.   Appends additional data to the same file.
# 3.   Reads and displays the final content of the file.
'''o/p -
Hello, Python!
Learning file handling in Python.'''
text=input('Enter text to write to the file:')

with open('output.txt','wt') as f:
    f.write(f'{text}\n')
    print('Data successfully written to output.txt\n')

text=input('Enter additional text to append:')
with open('output.txt','a') as f:
    f.write(f'{text}')
    print('Data successfully appended\n')

with (open('output.txt','r') as f):
    l1=f.readline()
    l2=f.readline()
    print(f'Final content of output.txt:\n {l1.strip()} \n {l2}')


