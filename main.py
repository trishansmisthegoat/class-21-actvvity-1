def prints(n):
    if (n<=0):
        return
    prints("codingal")
    prints(n/2)
    prints(n/2)
#T(n)=T(n/2)+0(1)When n>0 T(n)=0(1)when n<=0
#the resorces tree for T(n)=T(n/2)+0(1) will be: