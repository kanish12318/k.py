def binary_search(arr, target):
    left=0
    right=len(arr)-1
    steps=0
    while left<=right:
      steps+=1


      mid=(left+right)//2
      print(f"step {steps}: left={left}, right={right}, mid=({mid} value={arr[mid]})")
      if arr[mid]==target:
            return mid, steps
      elif arr[mid]<target:
            left=mid+1
      else:
            right=mid-1
    print("number not found")
    return -1
number=[1,2,3,4,5,6,18,78,88,99]
binary_search(number, 18)
def countdown(n):
    print("entering function, n=", n)
    if n==0:
        print("reached 0 stop recursion")
        return
    countdown(n-1)
    print("existing function,n=", n)
print("program started \n")
countdown(5)
print("program finishes \n")
