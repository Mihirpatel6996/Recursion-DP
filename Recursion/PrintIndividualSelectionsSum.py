
arr = [1,2,3]
n =len(arr)



def fun(index,current_sum):
  if index == n:
    print(current_sum)
    return
    
  take = fun(index+1, current_sum + arr[index])
  not_take = fun(index+1,current_sum)
  
fun(0,0)


"""
op :
6
3
4
1
5
2
3
0
"""
