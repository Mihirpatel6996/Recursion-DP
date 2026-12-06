# print all the selections in reverse order of the elements

arr = [1,2,3]
n = len(arr)

def fun(index,path):
  #base condition 
  if index < 0:
    print(path)
    return
  #take
  path.append(arr[index])
  fun(index-1, path)
  #not take
  path.pop()
  fun(index-1, path)

fun(n-1,[])

"""
OP:

[3, 2, 1]
[3, 2]
[3, 1]
[3]
[2, 1]
[2]
[1]
[]

"""



