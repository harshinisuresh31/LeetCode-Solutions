class Solution(object):
    def interpret(self, command):
        box = []
        for i in range (len(command)):
            if command[i] == "G":
                box.append("G")
            elif command[i] == "(" and command[i+1] == ")":
                box.append("o")
            elif command[i] == "(" and command[i+1] == "a":
                box.append("al")
        return "".join(box)