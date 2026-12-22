

def generate_binary_string(n):

    res = []


    def solve(flag,index,current):
        if index == n:
            res.append(current.copy())
            return


        if flag:
            current.append(0)

            solve(True,index + 1 , current)

            current[-1] = 1
            solve(False ,index+1 , current)
        else:
            current.append(0)
            current[-1] =0
            solve(True , index + 1 , current)
        current.pop()




    solve(True,0,[])
    return res

n = 4

binary_sub_strings = generate_binary_string(n)

print(binary_sub_strings)
print(len(binary_sub_strings))

