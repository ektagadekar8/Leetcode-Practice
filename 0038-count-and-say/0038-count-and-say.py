class Solution(object):
    def countAndSay(self, n):

        result = "1"

        for i in range(n - 1):

            new_result = ""
            count = 1

            for j in range(len(result)):

                if j + 1 < len(result) and result[j] == result[j + 1]:
                    count += 1

                else:
                    new_result += str(count) + result[j]
                    count = 1

            result = new_result

        return result