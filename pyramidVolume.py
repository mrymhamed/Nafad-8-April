##This compute the volume of pyrimdwith sequre base
#@sqrlen user input the side of sqr and @highet user input the highet of tringle
#@return it will compute the voulume of pyeimd



def pyramidSqr(sqrlen,highet):
    if sqrlen>=0 and highet>=0:
        volume = ((sqrlen**2) * highet)/3
        return volume
    else:
        return 0

sqrlen = int(input("Enter sqr len : "))
highet = int(input("Enter the highet: "))

volume = pyramidSqr(sqrlen,highet)

print("The Volume is :",volume)
