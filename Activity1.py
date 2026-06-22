a=int (input('Which question will you answer?\n1. What database is this?\n2. What database is this?\n'))
if a==1:
    b=input('Enter your answer: ').lower()
    if b=='non-relational':
        print('Correct answer!')
    else:
        print('Wrong')
elif a==2:
    b=input('Enter your answer: ').lower()
    if b=='relational':
        print('Correct answer!')
    else:
        print('Wrong')