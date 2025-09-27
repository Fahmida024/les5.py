#step1 start with the current element(1) the current element of the list
#step2 check if the current element is higher than the next element
#step3 if it's higer, then swap the two elements
#step4, move to the next element
#step5 repeat step 2, 3 and 4 untill you reached the end of the list
#step6 check if there are any more swaps, stop the sort if there are no more swaps

list=[5,3,6,8,7,2]
swap=True
repeat=False
n=len(list)
i=0
while swap==True and i<n-1:
    swap=False
    print(i+1,"passes")
    for g in range(0,n-1-i):
        if list[g] > list[g+1]:
            list[g], list[g+1]= list[g+1], list[g]
            swap=True
            print(list)
    if swap==False:
        break
    i=i+1

print(list)


