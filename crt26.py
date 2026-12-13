n='XIV'
b=0
for i in range(len(n)):
    if n[i]=='X':
        b+=10
    else:
        if n[i]=='V':
            b+=5
            if n[i-1]=='I':
                b-=1
            if n[i+1]=='I':
                b+=1
print(b)
        
