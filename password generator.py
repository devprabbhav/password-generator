import random as r
n=""
upper=['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
lower=[
'a','b','c','d','e','f','g','h','i','j','k','l','m',
'n','o','p','q','r','s','t','u','v','w','x','y','z'
]
numbers= ['0','1','2','3','4','5','6','7','8','9']
special = [
'!','@','#','$','%','^','&'
]
class ini:
    def __init__(self,l,u,n,s):
        self.l=l
        self.u=u
        self.n=n
        self.s=s


u= ini(lower,upper,numbers,special)

class main:
    def __init__(self):
        self.v=u
        self.func=gh
    def main(self):
        v=input("enter your name")
        print(f"welcome to the pass genrator {v}")
        self.func.func()


class choice:
    def func(self):
        global n
        global upper
        global lower
        global numbers
        global special

        choice_l=int(input("how many letters you want on your string"))
        for i in range(choice_l):
            if choice_l==0:
                break
            u=input("do you want upper or lower")
            if u=="upper":
                n=n+ r.choice(upper)
                print(f"for letter number {i+1}")
            elif u=="lower":
                n=n+r.choice(lower)
                print(f"for letter number {i+1}")
            else:
                print("invalid output")
                break
        choice_n=int(input('enter how many numbers you want'))
        for j in range(choice_n):
            if choice_n==0:
                break
            n=n+r.choice(numbers)
        choice_s= int(input('enter how many special characters  you want'))
        for f in range(choice_s):

            if choice_s==0:
             break
            else:
                n=n+r.choice(special)
        choice_shuffle=input("do you want to shuffle your password yes or no")
        if choice_shuffle=="yes":
            newr="-".join(n)
            final_list=newr.split("-")
            r.shuffle(final_list)
            final_str=""
            for l in final_list:
                final_str=final_str+l
            print(final_str)
            return final_str
        else:
            print(n)
            return n



gh=choice()

fg=main()
fg.main()




