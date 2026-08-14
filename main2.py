def ispal(s):
    left=0
    right=len(s)-1

    while right>=left:
        if not s[left]==s[right]:
            return False
        left+=1
        right-=1
    return True
print(ispal("racecar"))