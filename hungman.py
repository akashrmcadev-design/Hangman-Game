import random
words=["APPLE","CHAIR","PYTHON","PLANT","TEACHER"]
print("Simple Hungman Game")
def hungman():
    choice=random.choice(words)
    out=[]
    
    for l in range(len(choice)):
        out.append("_")
    print(" ".join(out))
    count=6

    while count>0:
        temp=out.copy()
        guess=input("enter guess:")
        if len(guess)==1 and guess.isalpha():
            if guess.capitalize() in out:
                print("\nAlready Entered try different Guess\n\n")
                continue
            
            for i in range(len(choice)):
                if guess.capitalize()==choice[i]:
                    out[i]=guess.capitalize()
                    
            print(" ".join(out))
            if "".join(out)==choice:
                print("\n\n CORRECT\n\n")
                break
            elif temp!=out:
                continue
            else:
                
                count-=1
                if count==0:
                    print("\n\nOOPS! Out Of Guess\n\n")
                    print(f"the word is '{choice}'\n\n")
                    break
                print("\nwrong guess {} chance remaining\n".format(count))
        else:
            print("More than 1 charector or Invalid input\n Enter only a Alphabet Charector")

            
     
while True:
    print("1 - Continue\n2 - Exit")
    try:
        ch=int(input("Enter Your Choice:"))
    except ValueError:
        print("Enter the valid input!\n\n")
        continue
    match ch:
        case 1:
            hungman()
        case 2:
            break
                
        case _:
            print("Invalid case")
