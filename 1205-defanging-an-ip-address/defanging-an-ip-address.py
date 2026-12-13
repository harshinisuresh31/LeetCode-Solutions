class Solution(object):
    def defangIPaddr(self, address):
        add = []
        for i in range(len(address)):
            if address[i] == ".":
                add.append("[.]")
            else:
                add.append(address[i])
        return "".join(add)