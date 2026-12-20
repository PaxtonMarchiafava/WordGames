
from pathlib import Path


blocksAvailable = ["PTXZQ", "SPBKF", "WZCKR", "OLIJX", "ZBXGF", "ACKEN", "LDKWF", "UMHEA", "YGVQR", "PYLSJ", "IDPCB", "QJ", "FJ$QV", "HGFOX", "AXDMZ", "SATBH", "SOYHW", "URIWO", "CMDUV", "TCNHD", "NSELY", "OTEGA", "ITNCO", "TEARB", "AMIGS", "MPRIN", "RLSDU", "OECDF", "FVSIP", "NEARH"]



def remove_value(data, value):
    for i in data:
        i[1] = [x for x in i[1] if x != value]



with open(Path(__file__).resolve().parent / "words.txt", "r", encoding="utf-8") as file:

    for line in file:

        phrase = line.strip() # turn line into just a list of letters
        phrase = phrase.replace(" ", "")
        
        print()
        print(phrase + ":")
        
        phrase = phrase.upper()
        possibleLetters = [[] for x in range(len(phrase))]      
        
        for char in range(len(phrase)): # map blocks to letters
            for block in range(len(blocksAvailable)):
                if phrase[char] in blocksAvailable[block]:
                    possibleLetters[char].append(block)
        
        # print(list(enumerate(possibleLetters)))
        sortedList = sorted(list(enumerate(possibleLetters)), key=lambda x: len(x[1])) # sort list by how many blocks are available to be used
        sortedList = [list(i) for i in sortedList] # Convert tuples to lists

        for i in range(len(phrase)):
            if sortedList[i][1]:
                print(blocksAvailable[sortedList[i][1][0]])
                remove_value(sortedList, sortedList[i][1][0])
            else:
                print("Word cannot be made")
                break
        
