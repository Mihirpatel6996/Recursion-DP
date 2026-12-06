

arr = [1,2,3]
n = len(arr)
ans = []

def fun(index,path):
  #base condition 
  if index == n:
    ans.append(path.copy())
    return
  #take
  path.append(arr[index])
  right = fun(index+1, path)
  #not take
  path.pop()
  left = fun(index+1, path)
  
  return ans

print(fun(0,[]))

"""
op:
[[1, 2, 3], [1, 2], [1, 3], [1], [2, 3], [2], [3], []]
"""



