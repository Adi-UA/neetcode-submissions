class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res=0
        rows,cols=len(grid),len(grid[0])
        seen=[[False]*cols for _ in range(rows)]
        def markIsland(i,j):
            nonlocal rows,cols,grid
            if not 0<=i<rows or not 0<=j<cols:
                return
            if grid[i][j]=="0" or seen[i][j]==True:
                return
            seen[i][j]=True
            markIsland(i-1,j)
            markIsland(i+1,j)
            markIsland(i,j-1)
            markIsland(i,j+1)
        for i in range(rows):
            for j in range(cols):
                if seen[i][j]:
                    print(i,j,"skip")
                    continue
                if grid[i][j]=="1":
                    print(i,j,"increase")
                    res+=1
                    markIsland(i,j)
        return res
