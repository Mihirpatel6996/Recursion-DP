s = "aba"
n = len(s)

def fun(index, path):

    # Base condition
  if index == n:
    return {path}

    # Take
  take = fun(index+1, path+s[index])

    # Not Take
  not_take = fun(index+1, path)
  

    # Aggregate
  return take|not_take

print(fun(0, ""))

"""
Op : {'', 'aba', 'ba', 'aa', 'a', 'b', 'ab'}

"""
