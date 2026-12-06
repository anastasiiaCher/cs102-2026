a=int(input())
b=int(input())
f=open('input.txt', 'w')
f.write(a)
f.write(b)
f.close
while True:
    line=f.readline()
    if len(line)==0:
        break
f.close()
print (a+b*b)
