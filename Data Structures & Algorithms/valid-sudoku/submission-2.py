class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #Create Temp HashSet
        tempHash = set()
        x = 0
        y = 0

        subx = 1
        suby = 1

        #Go through each row and confirm that there isn't a duplicate
        while y < 9:
            for char in board[y]:
                if (char != "."):
                    if (char not in tempHash):
                        tempHash.add(char)
                    else:
                        return False
            y+=1
            tempHash.clear()
        
        #reset y iterator
        y = 0

        #Go through each column and confirm that there isn't a duplicate
        while x < 9:
            while y < 9:
                char = board[y][x]
                if (char != "."):
                    if (char not in tempHash):
                        tempHash.add(char)
                    else:
                        return False
                y+=1
            x+=1
            y=0
            tempHash.clear()
        
        #reset x & y
        x = y = 0
        iteratorY = 0
        iteratorX = 0
        tempHash.clear()

        #Go through each 3x3 sub-box and confirm that there isn't a duplicate
        while iteratorX < 3:
            while iteratorY < 3:
                while y < 3:
                    myList = board[y+3*iteratorY][3*iteratorX:3+3*iteratorX]
                    for char in myList:
                        if (char != "."):
                            if (char not in tempHash):
                                tempHash.add(char)
                            else:
                                return False
                    y += 1
                iteratorY += 1

                tempHash.clear()
                y = 0
            iteratorY = 0
            iteratorX += 1
            

        #return true 
        return True