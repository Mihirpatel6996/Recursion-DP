arr = [1, 2, 3]
n = len(arr)

def fun(index, path):
  if index == n:
    return [path.copy()]
    
  path.append(arr[index])
  take = fun(index+1,path)
  path.pop()
  not_take = fun(index+1, path)

  return take+not_take


"""
o/p:
[[1, 2, 3], [1, 2], [1, 3], [1], [2, 3], [2], [3], []]

"""
