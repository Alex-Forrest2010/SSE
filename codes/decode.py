import string

alpha = string.ascii_lowercase
alpha *= 2
def decode(stepStart: str, stepArray: list, signArray: list):
    message: list = []
    stepStartIndex = alpha.index(stepStart)
    pos = stepStartIndex
    for i in range(0,len(stepArray)):
        if signArray[i] == "+":
            pos += int(stepArray[i])
        elif signArray[i] == "-":
            pos -= int(stepArray[i])
        message.append(alpha[pos])
    return message

if __name__ == "__main__":
    print(decode("a",[0, 1, 1, 1, 1],['+', '+', '+', '-', '-']))
