
# My solution
def generate_valid_paranthesis(n):
    res = []
    def solve(last_open,index,current,opened):
        print("opened :",opened)
        if opened > n:
            return
        if opened < 0:
            return
        if len(current) >= (n*2):
            if last_open:
                opened -=1
            if opened == 0:
                res.append(current)
            return

        current += "("


        solve(True,index + 1 , current , opened + 1 )

        current = current[:-1] + ")"


        solve(False , index+1 , current , opened - 1)


    solve(True, 0 , "(",1)
    return res


## standard solution
def generate_valid_paranthesis(n):


    res = []
    def solve(current,open_count,close_count):



        if len(current) >= (2 * n):
            res.append(current)
            return


        if open_count < n:
            solve(current + "(" , open_count + 1 , close_count )
        if close_count < open_count :
            solve(current + ")" , open_count , close_count + 1)
    solve("(",1 , 0)
    return res


n = 3
p = generate_valid_paranthesis(n)
print(p)
print(len(p))

## optimal solution
class Solution:
    def permute(self, current, ans, n, m):
        if n == 0:
            ans.append(current + m*')')
            return

        if n > 0:
            self.permute(current + '(', ans, n-1, m+1) 
        if m > 0:
            self.permute(current + ')', ans, n, m-1)
        return


    def generateParenthesis(self, n: int) -> list[str]:
        current, ans = "", []
        self.permute(current, ans, n, 0)
        return ans
