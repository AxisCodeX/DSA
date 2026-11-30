
def maximun_sub_arry(arr):
   prev_sum = float("-inf")
   cur_sum = 0
   for el in arr:
      cur_sum += el
      prev_sum = max( cur_sum , prev_sum)
      cur_sum = 0 if cur_sum <0 else cur_sum

   return prev_sum



arr = [-2,1,-3,4,-1,2,1,-5,4]
t = maximun_sub_arry(arr)
print(t)
