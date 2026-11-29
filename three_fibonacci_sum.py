class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        a=0
        b=1
        c=1
        while a+b+c<n:          #generate fibonacci like no. until their sum reaches n
            a,b,c = b,c,b+c     #update to next fibonacci numbers
        
        return a+b+c==n         #check if sum equals