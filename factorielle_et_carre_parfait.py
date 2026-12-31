def factorielle(n) :
    o = 1
    for i in range (1,n+1):
        
        o = o * i
    return o 

def est_carre_parfait (p):
    for i in range (p+1):
        if i * i  == p:
            return True
    return False


print(factorielle(5))
print(factorielle(0))
print(est_carre_parfait(49))
print(est_carre_parfait(50))