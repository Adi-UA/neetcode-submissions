class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows,cols=len(heights),len(heights[0])
        def dfs(r,c,visited,prev):
            nonlocal rows, cols
            if not 0<=r<rows or not 0<=c<cols:
                return
            if (r,c) in visited or heights[r][c]<prev:
                return
            visited.add((r,c))
            dfs(r-1,c,visited,heights[r][c])
            dfs(r+1,c,visited,heights[r][c])
            dfs(r,c-1,visited,heights[r][c])
            dfs(r,c+1,visited,heights[r][c])
        pac,atl=set(),set()
        for c in range(cols):
            dfs(0,c,pac,heights[0][c])
            dfs(rows-1,c,atl,heights[rows-1][c])
        for r in range(rows):
            dfs(r,0,pac,heights[r][0])
            dfs(r,cols-1,atl,heights[r][cols-1])
        res=[]
        for x,y in pac:
            if (x,y) in atl:
                res.append([x,y])
        return res
            