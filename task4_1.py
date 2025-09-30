

try:
    with open('email.txt') as source, open('gmail.txt', 'w') as target:
        for line in source:
            _, email = line.split()
            if email.endswith('@gmail.com'):
                target.write(f'{email}\n')
except Exception as e:
    print(e)

# python task4_1.py