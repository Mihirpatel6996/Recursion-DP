s = "abc"
n =len(s)
ans=[]


def fun(index,path):
  if index == n:
    return [path]

  take = fun(index+1, path+s[index])
  not_take = fun(index+1,path)

  return take+not_take
  
print(fun(0,""))


"""
OP: ['abc', 'ab', 'ac', 'a', 'bc', 'b', 'c', '']
"""
