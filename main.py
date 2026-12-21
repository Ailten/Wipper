from time import sleep

i = 0
while True:
    i+=1

    sleep(2)
    print(f'test {i}')
    if(i == 10):
        break

print('end')
