def traprainwater(heights):
    left=0
    right=len(heights)-1
    leftmax=0
    rightmax=0
    water=0

    while left<right:
        if heights[left]<=heights[right]:
            if heights[left]>=leftmax:
                leftmax=heights[left]
            else:
                water+=leftmax-heights[left]
            left+=1
        else:
            if heights[right]>=rightmax:
                rightmax=heights[right]
            else:
                water+=rightmax-heights[right]
            right-=1

    return water

a=[3,0,2,0,4]
print(traprainwater(a))