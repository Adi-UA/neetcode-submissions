class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows,cols=len(heights),len(heights[0])
        deltas=[[0,1],[0,-1],[1,0],[-1,0]]
        res=[]
        visited=set()
        def flowsToPacific(r,c):
            nonlocal rows,cols,deltas
            if (r,c) in visited:
                return False
            visited.add((r,c))
            if r==0 or c==0:
                return True
            for dr,dc in deltas:
                newR,newC=r+dr,c+dc
                if newR<0 or newR==rows or newC<0 or newC==cols:
                    continue
                if heights[newR][newC]<=heights[r][c] and flowsToPacific(newR,newC):
                    return True
            return False
        def flowsToAtlantic(r,c):
            nonlocal rows,cols,deltas
            if (r,c) in visited:
                return False
            visited.add((r,c))
            if r==rows-1 or c==cols-1:
                return True
            for dr,dc in deltas:
                newR,newC=r+dr,c+dc
                if newR<0 or newR==rows or newC<0 or newC==cols:
                    continue
                if heights[newR][newC]<=heights[r][c] and flowsToAtlantic(newR,newC):
                    return True
            return False
        for r in range(rows):
            for c in range(cols):
                visited=set()
                if flowsToPacific(r,c):
                    visited=set()
                    if flowsToAtlantic(r,c):
                        res.append([r,c])
        return res
        