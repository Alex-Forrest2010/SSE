from array import array
import string


class code:
    def __init__(self,decoded,startingLetter,stepValues,signValues):
        self.decoded = decoded
        self.startingLetter = startingLetter
        self.stepValues = stepValues
        self.signValues = signValues
alpha = string.ascii_lowercase
def encode(startLetter: str, stringToEncode) -> code:
    stepValues = []
    signValues = []
    startPos = alpha.index(startLetter)
    stringToEncode = stringToEncode.replace(" ","")
    for i in range(0,len(stringToEncode)):
        nextPos = alpha.index(stringToEncode[i])
        if (startPos - nextPos) > 0:
            stepValues.append(startPos - nextPos)
            signValues.append("-")
        else:
            stepValues.append(nextPos - startPos)
            signValues.append("+")
        startPos = nextPos

# implemented this to allow for text wrapping, even though earlier i decided no text wrapping :(
# spend 30 mins trying to solve a problem :/
#    for i in range(0,len(stepValues)):
#        if stepValues[i] > (26/2):
#            stepValues[i] = abs(26-stepValues[i])
#            match signValues[i]:
#                case "-":
#                    signValues[i] = "+"
#                case "+":
#                    signValues[i] = "-"
    return code(stringToEncode,startLetter,stepValues,signValues)

if __name__ == "__main__":
    myCode = encode("a","abcba")
    print(myCode.startingLetter,myCode.stepValues,myCode.signValues)
