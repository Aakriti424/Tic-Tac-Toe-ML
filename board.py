global count
count1=0
pallet=['.', '.', '.',
         '.', '.', '.',
         '.','.', '.']

def board():
    count=0
    print("______________")
    for i in pallet:
        count=count+1
        if (count<3) or (count>3 and count<6) or (count>6 and count<9):
            print(i," | ",end=" ")
        else:
            print(i)
            print("___|_____|____")


def cross(cross_data):
    if pallet[cross_data-1]=='.':
        pallet[cross_data-1]='X'
        return True


def circle(circle_data):
    if pallet[circle_data-1]=='.':
        pallet[circle_data-1]='O'
        return True
        
    else:
        print("This location is already filled.")  

while count1<=9:
    print(count1)
    if count1==9:
        break
    else:
        cross_data=int(input("Enter the location to be crossed((1 to 9):"))
        fall=cross(cross_data)
        if fall is True:
            board()
        else:
            print("This palce is filled")
            continue
        count1=count1+1
    if count1==9:
        break
    else:
        circle_data=int(input("Enter the location to be circled((1 to 9):"))
        fall=circle(circle_data)
        if fall is True:
            board()
        else:
            print("This palce is filled")
    count1=count1+1

if pallet[0]=='X' or pallet[1]=='X'or pallet[2]=='X':
    if(((pallet[0]==pallet[1]) and (pallet[1]==pallet[2]))or 
    ((pallet[0]==pallet[3]) and (pallet[3]==pallet[4])) or 
    ((pallet[0]==pallet[4]) and (pallet[4]==pallet[8])) or 
    ((pallet[6]==pallet[7]) and (pallet[7]==pallet[8])) or 
    ((pallet[2]==pallet[5]) and (pallet[5]==pallet[8])) or 
    ((pallet[1]==pallet[4]) and (pallet[4]==pallet[7]))) : 
        print("Cross has won the match")
    else:
        print("Circle has won the match")
    



    
    
            
        
    

