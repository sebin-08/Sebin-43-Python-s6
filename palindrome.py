str="malayalam"
orig = str
rev = ''
i=len(str)
while i<=0:
    rev = rev + str[i]
    
if(rev == orig):
    print("Is palindrome")
