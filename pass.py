x=int(input('Enter a range: '))

for i in range(x):
    if i%20==0:
        print('twist')
    elif i % 15==0:
        print('buzz')   
    elif i % 10==0:
        print('fuzz')
    elif i % 5==0:
        pass
    else:
        print(i)       
        