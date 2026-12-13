n=input()
d={
    'M':1000,'CM':900,'D':500,'CD':400,'C':100,'XC':90,'L':50,'XL':40,10:'X',9:'IX',5:'V',4:'IV',1:'I'
  }
r=0
for i in d.keys():
    for j in range(len(n)):
        if i==n[j]:
            r+=d[i]
        elif j+1>len(n)-1:
            break
        else:
            r+=d[i]
print(r)
