arr = [1,2,3]
n = len(arr)

def fun(index, current_sum):

    # Base condition
  if index == n:
    return [current_sum]

    # Take
  take = fun(index+1, current_sum+arr[index])

    # Not Take
  not_take = fun(index+1, current_sum)

  return take+not_take
  

    

print(fun(0, 0))
