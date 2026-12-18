class Solution:
    def checkValidString(self, s: str) -> bool:
        lpars = []
        stars = []

        for idx, c in enumerate(s):
            match c:
                case "(":
                    lpars.append(idx)
                case ")":
                    if lpars: lpars.pop()
                    elif stars: stars.pop()
                    else:
                        return False
                case "*":
                    stars.append(idx)

        while lpars:
            if stars and stars[-1] > lpars[-1]:
                stars.pop()
                lpars.pop()
            else:
                return False

        return True