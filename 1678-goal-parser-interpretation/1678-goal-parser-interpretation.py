class Solution:
    def interpret(self, command: str) -> str:
        s = ""
        for i in range(len(command)):
            if command[i] == 'G':
                s += 'G'
            elif command[i] == '(' and command[i+1] == ')':
                s += 'o'
            elif command[i] == '(' and command[i+1] != ')':
                continue
            elif command[i] == 'a':
                s += 'a'
            elif command[i] == 'l':
                s += 'l'
        return s


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna