class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            pu, pv = find(u), find(v)

            if pu == pv:
                ans.append(True)
                continue

            ok = True

            for x, y in restrictions:
                px, py = find(x), find(y)

                if (pu == px and pv == py) or (pu == py and pv == px):
                    ok = False
                    break

            ans.append(ok)

            if ok:
                parent[pv] = pu

        return ans
