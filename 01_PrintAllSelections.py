# print all selections 


arr = [1,2,3]
n = len(arr)

def fun(index,path):
  #base condition 
  if index == n:
    print(path)
    return
  #take
  path.append(arr[index])
  fun(index+1, path)

  #not take
  path.pop()
  fun(index+1, path)

fun(0,[])


"""
op: 
[1, 2, 3]
[1, 2]
[1, 3]
[1]
[2, 3]
[2]
[3]
[]

"""



