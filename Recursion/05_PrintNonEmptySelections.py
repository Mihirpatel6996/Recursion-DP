arr = [1,2,3]
n =len(arr)


def fun(index,path):
  if index == n:
    if len(path)!=0 :
      print(path)
    return

  path.append(arr[index])
  take = fun(index+1,path)
  path.pop()
  not_take = fun(index+1,path)

fun(0, [])


"""
op:
[1, 2, 3]
[1, 2]
[1, 3]
[1]
[2, 3]
[2]
[3]


"""
