arr = [1,2,3]
n =len(arr)
ans=[]



def fun(index,current_sum):
  if index == n:
    return [current_sum]
    
  take = fun(index+1, current_sum + arr[index])
  not_take = fun(index+1,current_sum)

  return take+not_take
  
print(fun(0,0))


# op : [6, 3, 4, 1, 5, 2, 3, 0]
