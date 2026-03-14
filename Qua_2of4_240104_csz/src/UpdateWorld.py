import random
import numpy as np
import copy
from collections import Counter
import math
import matplotlib.pyplot as plt
import itertools as it

def calGridDis(grid1, grid2):
    gridDis = np.linalg.norm(np.array(grid1) - np.array(grid2), ord=1)
    return gridDis

def computeAngleBetweenTwoVectors(vector1, vector2):
    vector1 = np.array(vector1)
    vector2 = np.array(vector2)
    lenthOfVector1 = np.sqrt(vector1.dot(vector1))
    lenthOfVector2 = np.sqrt(vector2.dot(vector2))
    cosAngle = vector1.dot(vector2) / (lenthOfVector1 * lenthOfVector2)
    if cosAngle < -1:
        cosAngle = -1
    elif cosAngle > 1:
        cosAngle = 1
    angle = math.degrees(np.arccos(cosAngle))
    return angle

def indexCertainNumberInList(list, number):
    indexList = [i for i in range(len(list)) if list[i] == number]
    return indexList


class InitialWorld():
    def __init__(self, bounds):
        self.bounds = bounds

    def __call__(self, minDistanceBetweenGrids, maxDistanceBerweenGrids):
        playerGrid = (random.randint(self.bounds[0], self.bounds[2]),
                      random.randint(self.bounds[1], self.bounds[3]))
        [meshGridX, meshGridY] = np.meshgrid(range(self.bounds[0], self.bounds[2] + 1, 1),
                                             range(self.bounds[1], self.bounds[3] + 1, 1))
        distanceOfPlayerGrid = abs(meshGridX - playerGrid[0]) + abs(meshGridY - playerGrid[1])
        target1GridArea = np.where(distanceOfPlayerGrid > minDistanceBetweenGrids)
        target1GridIndex = random.randint(0, len(target1GridArea[0]) - 1)
        target1Grid = tuple([meshGridX[target1GridArea[0][target1GridIndex]][target1GridArea[1][target1GridIndex]], meshGridY[target1GridArea[0][target1GridIndex]][target1GridArea[1][target1GridIndex]]])
        distanceOfTarget1Grid = abs(meshGridX - target1Grid[0]) + abs(meshGridY - target1Grid[1])
        target2GridArea = np.where((distanceOfPlayerGrid > minDistanceBetweenGrids) * (distanceOfTarget1Grid > minDistanceBetweenGrids) * (distanceOfTarget1Grid < maxDistanceBerweenGrids) == True)
        target2GridIndex = random.randint(0, len(target2GridArea[0]) - 1)
        target2Grid = tuple([meshGridX[target2GridArea[0][target2GridIndex]][target2GridArea[1][target2GridIndex]], meshGridY[target2GridArea[0][target2GridIndex]][target2GridArea[1][target2GridIndex]]])
        vectorBetweenTarget1AndPlayer = np.array(target2Grid) - np.array(playerGrid)
        vectorBetweenTarget2AndPlayer = np.array(target1Grid) - np.array(playerGrid)
        angle = computeAngleBetweenTwoVectors(vectorBetweenTarget1AndPlayer, vectorBetweenTarget2AndPlayer)
        return target1Grid, target2Grid, playerGrid, angle


class InitialWorldDyadic():
    def __init__(self, bounds):
        self.bounds = bounds

    def __call__(self, minDistanceBetweenGrids, maxDistanceBetweenGrids):
        playerGrid = (random.randint(self.bounds[0], self.bounds[2]),
                      random.randint(self.bounds[1], self.bounds[3]))
        player2Grid = (self.bounds[2] - playerGrid[0],
                       self.bounds[3] - playerGrid[1]) #借助玩家1的位置坐标，为了保证始终是对称的
        [meshGridX, meshGridY] = np.meshgrid(range(self.bounds[0], self.bounds[2] + 1, 1),
                                             range(self.bounds[1], self.bounds[3] + 1, 1))
        distanceOfPlayer1Grid = abs(meshGridX - playerGrid[0]) + abs(meshGridY - playerGrid[1])
        distanceOfPlayer2Grid = abs(meshGridX - player2Grid[0]) + abs(meshGridY - player2Grid[1])
        distanceOfPlayerGrid = abs(meshGridX - playerGrid[0]) + abs(meshGridY - playerGrid[1]) + abs(meshGridX - player2Grid[0]) + abs(meshGridY - player2Grid[1])
        target1GridArea = np.where(distanceOfPlayerGrid > minDistanceBetweenGrids)
        target1GridIndex = random.randint(0, len(target1GridArea[0]) - 1)
        target1Grid = tuple([meshGridX[target1GridArea[0][target1GridIndex]][target1GridArea[1][target1GridIndex]], meshGridY[target1GridArea[0][target1GridIndex]][target1GridArea[1][target1GridIndex]]])
        distanceOfTarget1Grid = abs(meshGridX - target1Grid[0]) + abs(meshGridY - target1Grid[1])

        target2GridArea = np.where((distanceOfPlayerGrid > minDistanceBetweenGrids) * (distanceOfTarget1Grid > minDistanceBetweenGrids) * (distanceOfTarget1Grid < maxDistanceBerweenGrids) == True)
        target2GridIndex = random.randint(0, len(target2GridArea[0]) - 1)
        target2Grid = tuple([meshGridX[target2GridArea[0][target2GridIndex]][target2GridArea[1][target2GridIndex]], meshGridY[target2GridArea[0][target2GridIndex]][target2GridArea[1][target2GridIndex]]])
        vectorBetweenTarget1AndPlayer = np.array(target2Grid) - np.array(playerGrid) 
        vectorBetweenTarget2AndPlayer = np.array(target1Grid) - np.array(playerGrid)
        vectorBetweenTarget1AndPlayer2 = np.array(target2Grid) - np.array(player2Grid)
        vectorBetweenTarget2AndPlayer2 = np.array(target1Grid) - np.array(player2Grid)
        angle1 = computeAngleBetweenTwoVectors(vectorBetweenTarget1AndPlayer, vectorBetweenTarget2AndPlayer)
        angle2 = computeAngleBetweenTwoVectors(vectorBetweenTarget1AndPlayer2, vectorBetweenTarget2AndPlayer2)
        return target1Grid, target2Grid, playerGrid, player2Grid, angle1, angle2
    
class InitialWorldQuaternary():
    def __init__(self, bounds):
        self.bounds = bounds

    def __call__(self, minDistanceBetweenGrids, maxDistanceBetweenGrids):
        # 目标格子的坐标
        targetA1Grid = (4, 4)
        targetB1Grid = (4, 10)
        targetB2Grid = (10, 4)
        targetA2Grid = (10, 10)

        # playerGrid和player2Grid的坐标
        playerGrid = (2, 7)
        player2Grid = (12, 7)

        # 其余的代码保持不变

        return targetA1Grid, targetA2Grid, targetB1Grid, targetB2Grid, playerGrid, player2Grid

class UpdateWorld():
    def __init__(self, bounds, condition, minDistance, maxDistance):
        self.condition = condition
        self.bounds = bounds
        self.minDistance = minDistance
        self.maxDistance = maxDistance

    def __call__(self, oldTargetGrid, playerGrid, designValue):
        condition = copy.deepcopy(self.condition)

        pause = True
        while pause:
            if len(condition) != 0:
                if designValue not in condition:
                    nextCondition = np.random.choice(condition)
                else:
                    nextCondition = designValue

                distance = np.linalg.norm(np.array(oldTargetGrid) - np.array(playerGrid), ord=1) + nextCondition

                [meshGridX, meshGridY] = np.meshgrid(range(self.bounds[0], self.bounds[2] + 1, 1),
                                                     range(self.bounds[1], self.bounds[3] + 1, 1))

                distanceOfPlayerGrid = abs(meshGridX - playerGrid[0]) + abs(meshGridY - playerGrid[1])
                distanceOfOldTargetGrid = abs(meshGridX - oldTargetGrid[0]) + abs(meshGridY - oldTargetGrid[1])

                newTargetGridAreaIndex = np.where((distanceOfPlayerGrid == distance) * (
                    distanceOfOldTargetGrid >= self.minDistance) * (
                    distanceOfOldTargetGrid <= self.maxDistance) == True)

                if len(newTargetGridAreaIndex[0]) != 0 and distance != 0:
                    newTargetGridArea = [[meshGridX[newTargetGridAreaIndex[0][index]][newTargetGridAreaIndex[1][index]],
                                          meshGridY[newTargetGridAreaIndex[0][index]][newTargetGridAreaIndex[1][index]]] for index in range(len(newTargetGridAreaIndex[0]))]

                    vectorBetweenNewTargetAndPlayer = [np.array(target) - np.array(playerGrid) for target in newTargetGridArea]
                    vectorBetweenOldTargetAndPlayer = np.array(oldTargetGrid) - np.array(playerGrid)
                    angle = [computeAngleBetweenTwoVectors(vector, vectorBetweenOldTargetAndPlayer) for vector in
                             vectorBetweenNewTargetAndPlayer]
                    try:
                        maxAngleIndex = indexCertainNumberInList(angle, max(angle))
                        gridIndex = np.random.choice(maxAngleIndex, 1)
                        newTargetGrid = tuple(newTargetGridArea[gridIndex[0]])
                        pause = False
                        maxAngle = max(angle)
                    except ValueError as e:
                        print(playerGrid, oldTargetGrid, angle)
                else:
                    if len(condition) != 0:
                        condition.remove(nextCondition)

            else:
                newTargetGridAreaIndex = np.where((distanceOfOldTargetGrid > self.minDistance) * (
                    distanceOfPlayerGrid + self.minDistance < self.maxDistance) == True)

                newTargetGridArea = [[meshGridX[newTargetGridAreaIndex[0][index]][newTargetGridAreaIndex[1][index]],
                                      meshGridY[newTargetGridAreaIndex[0][index]][newTargetGridAreaIndex[1][index]]]
                                     for index in range(len(newTargetGridAreaIndex[0]))]

                newTargetGrid = newTargetGridArea[random.randint(0, len(newTargetGridArea) - 1)]
                vectorBetweenNewTargetAndPlayer = np.array(newTargetGrid) - np.array(playerGrid)
                vectorBetweenOldTargetAndPlayer = np.array(oldTargetGrid) - np.array(playerGrid)
                maxAngle = computeAngleBetweenTwoVectors(vectorBetweenNewTargetAndPlayer, vectorBetweenOldTargetAndPlayer)
                nextCondition = "None"
                pause = False
        return newTargetGrid, nextCondition, maxAngle


class UpdateMapQua():
    def __init__(self, conditionList, updateOneBean):
        self.conditionList = conditionList
        self.updateOneBean = updateOneBean #调用updateWorld

    def __call__(self, oldTarget1Grid, oldTarget2Grid, player1Grid, player2Grid, designValue):

        deltaDis1 = int(designValue/2)
        deltaDis2 = designValue - deltaDis1

        distance1 = np.linalg.norm(np.array(oldTarget1Grid) - np.array(player1Grid), ord=1) + np.linalg.norm(np.array(oldTarget2Grid) - np.array(player2Grid), ord=1)
        distance2 = np.linalg.norm(np.array(oldTarget1Grid) - np.array(player2Grid), ord=1) + np.linalg.norm(np.array(oldTarget2Grid) - np.array(player1Grid), ord=1)

        if distance1 > distance2:
            oldTargetForP1 = oldTarget2Grid
            oldTargetForP2 = oldTarget1Grid
        else:
            oldTargetForP1 = oldTarget1Grid
            oldTargetForP2 = oldTarget2Grid

        isOverlap = True
        while isOverlap:
            newTargetGrid1, nextCondition1, _ = self.updateOneBean(oldTargetForP1, player1Grid, deltaDis1)
            newTargetGrid2, nextCondition2, _ = self.updateOneBean(oldTargetForP2, player2Grid, deltaDis2)
            nextCondition = nextCondition1 + nextCondition2

            isOverlap = (newTargetGrid1 == newTargetGrid2) or (newTargetGrid1 == player1Grid) or (newTargetGrid1 == player2Grid) or (newTargetGrid2 == player1Grid) or (newTargetGrid2 == player2Grid)

        return newTargetGrid1, newTargetGrid2, nextCondition


class UpdateWorldDyadic():
    def __init__(self, bounds, condition, minDistance, maxDistance, updatePlayerPosition):
        self.condition = condition
        self.bounds = bounds
        self.minDistance = minDistance
        self.maxDistance = maxDistance
        self.updatePlayerPosition = updatePlayerPosition

    def __call__(self, oldTargetGrid, playerGrid, player2Grid, designValue):
        condition = copy.deepcopy(self.condition)
        pause = True
        selfPosUpdataForOnce = True
        while pause:
            if selfPosUpdataForOnce and self.updatePlayerPosition:

                [meshGridX, meshGridY] = np.meshgrid(range(self.bounds[0], self.bounds[2] + 1, 1),
                                                     range(self.bounds[1], self.bounds[3] + 1, 1))
                distanceOfPlayerGrid = abs(meshGridX - oldTargetGrid[0]) + abs(meshGridY - oldTargetGrid[1])
                originalDistance = abs(playerGrid[0] - oldTargetGrid[0]) + abs(playerGrid[1] - oldTargetGrid[1])
#                playerGridArea = np.where(((distanceOfPlayerGrid == originalDistance) * (distanceOfPlayerGrid > self.minDistance)) == True)
                playerGridArea = np.where((distanceOfPlayerGrid == originalDistance) == True)

                if len(playerGridArea[0]) < 2:
                    playerGridIndex = [0,0]
                else:
                    playerGridIndex = random.sample(range(0,len(playerGridArea[0])),2)

                oneLeftAtOriginalPos = True
                if oneLeftAtOriginalPos:
                    if random.choice([True, False]):
                        playerGrid = tuple(
                        [meshGridX[playerGridArea[0][playerGridIndex[0]]][playerGridArea[1][playerGridIndex[0]]],
                         meshGridY[playerGridArea[0][playerGridIndex[0]]][playerGridArea[1][playerGridIndex[0]]]])
                    else:
                        player2Grid = tuple(
                        [meshGridX[playerGridArea[0][playerGridIndex[0]]][playerGridArea[1][playerGridIndex[0]]],
                         meshGridY[playerGridArea[0][playerGridIndex[0]]][playerGridArea[1][playerGridIndex[0]]]])
                else:
                    playerGrid = tuple(
                        [meshGridX[playerGridArea[0][playerGridIndex[0]]][playerGridArea[1][playerGridIndex[0]]],
                         meshGridY[playerGridArea[0][playerGridIndex[0]]][playerGridArea[1][playerGridIndex[0]]]])
                    player2Grid = tuple(
                        [meshGridX[playerGridArea[0][playerGridIndex[1]]][playerGridArea[1][playerGridIndex[1]]],
                     meshGridY[playerGridArea[0][playerGridIndex[1]]][playerGridArea[1][playerGridIndex[1]]]])
                selfPosUpdataForOnce = False

            if len(condition) != 0:
                if designValue not in condition:
                    nextCondition = np.random.choice(condition)
                else:
                    nextCondition = designValue
                distance = np.linalg.norm(np.array(oldTargetGrid) - np.array(playerGrid), ord=1) + nextCondition

                [meshGridX, meshGridY] = np.meshgrid(range(self.bounds[0], self.bounds[2] + 1, 1),
                                                     range(self.bounds[1], self.bounds[3] + 1, 1))

                distanceOfPlayerGrid = abs(meshGridX - playerGrid[0]) + abs(meshGridY - playerGrid[1])
                distanceOfOldTargetGrid = abs(meshGridX - oldTargetGrid[0]) + abs(meshGridY - oldTargetGrid[1])

                newTargetGridAreaIndex = np.where((distanceOfPlayerGrid == distance) * (
                    distanceOfOldTargetGrid >= self.minDistance) * (
                    distanceOfOldTargetGrid <= self.maxDistance) == True)



                if len(newTargetGridAreaIndex[0]) != 0 and distance != 0:
                    newTargetGridArea = [[meshGridX[newTargetGridAreaIndex[0][index]][newTargetGridAreaIndex[1][index]],
                                          meshGridY[newTargetGridAreaIndex[0][index]][newTargetGridAreaIndex[1][index]]] for index in range(len(newTargetGridAreaIndex[0]))]

                    vectorBetweenNewTargetAndPlayer = [np.array(target) - np.array(playerGrid) for target in newTargetGridArea]
                    vectorBetweenOldTargetAndPlayer = np.array(oldTargetGrid) - np.array(playerGrid)
                    angle1 = [computeAngleBetweenTwoVectors(vector, vectorBetweenOldTargetAndPlayer) for vector in
                             vectorBetweenNewTargetAndPlayer]
                    vectorBetweenNewTargetAndPlayer2 = [np.array(target) - np.array(player2Grid) for target in
                                                       newTargetGridArea]
                    vectorBetweenOldTargetAndPlayer2 = np.array(oldTargetGrid) - np.array(player2Grid)
                    angle2 = [computeAngleBetweenTwoVectors(vector, vectorBetweenOldTargetAndPlayer2) for vector in
                             vectorBetweenNewTargetAndPlayer2]
                    try:
                        maxAngleIndex = indexCertainNumberInList(angle1, max(angle1))
                        gridIndex = np.random.choice(maxAngleIndex, 1)
                        newTargetGrid = tuple(newTargetGridArea[gridIndex[0]])
                        pause = False
                        maxAngle1 = max(angle1)
                        maxAngle2 = max(angle2)
                    except ValueError as e:
                        print(playerGrid,player2Grid, oldTargetGrid, angle1)
                else:
                    if len(condition) != 0:
                        condition.remove(nextCondition)

            else:
                newTargetGridAreaIndex = np.where((distanceOfOldTargetGrid > self.minDistance) * (
                    distanceOfPlayerGrid + self.minDistance < self.maxDistance) == True)

                newTargetGridArea = [[meshGridX[newTargetGridAreaIndex[0][index]][newTargetGridAreaIndex[1][index]],
                                      meshGridY[newTargetGridAreaIndex[0][index]][newTargetGridAreaIndex[1][index]]]
                                     for index in range(len(newTargetGridAreaIndex[0]))]

                newTargetGrid = newTargetGridArea[random.randint(0, len(newTargetGridArea) - 1)]
                vectorBetweenNewTargetAndPlayer = np.array(newTargetGrid) - np.array(playerGrid)
                vectorBetweenOldTargetAndPlayer = np.array(oldTargetGrid) - np.array(playerGrid)
                maxAngle1 = computeAngleBetweenTwoVectors(vectorBetweenNewTargetAndPlayer, vectorBetweenOldTargetAndPlayer)
                vectorBetweenNewTargetAndPlayer2 = np.array(newTargetGrid) - np.array(player2Grid)
                vectorBetweenOldTargetAndPlayer2 = np.array(oldTargetGrid) - np.array(player2Grid)
                maxAngle2 = computeAngleBetweenTwoVectors(vectorBetweenNewTargetAndPlayer2,
                                                          vectorBetweenOldTargetAndPlayer2)

                nextCondition = "None"
                pause = False
        return newTargetGrid, nextCondition, maxAngle1, maxAngle2, playerGrid, player2Grid

class UpdateWorldQua():
    def __init__(self, bounds, condition, minDistance, maxDistance,updateOneBean):
        self.condition = condition
        self.bounds = bounds
        self.minDistance = minDistance
        self.maxDistance = maxDistance
        self.updateOneBean = updateOneBean #调用updateWorld
    def __call__(self, oldTarget1Grid, oldTarget2Grid, player1Grid, player2Grid, designValue):

        deltaDis1 = int(designValue/2)  
        deltaDis2 = designValue - deltaDis1

        distance1 = np.linalg.norm(np.array(oldTarget1Grid) - np.array(player1Grid), ord=1) + np.linalg.norm(np.array(oldTarget2Grid) - np.array(player2Grid), ord=1)
        distance2 = np.linalg.norm(np.array(oldTarget1Grid) - np.array(player2Grid), ord=1) + np.linalg.norm(np.array(oldTarget2Grid) - np.array(player1Grid), ord=1)
        if distance1 > distance2:
            oldTargetForP1 = oldTarget2Grid
            oldTargetForP2 = oldTarget1Grid
        else:
            oldTargetForP1 = oldTarget1Grid
            oldTargetForP2 = oldTarget2Grid
        loop = 0
        while True:

            newTargetGrid1,nextCondition, maxAngle = self.updateOneBean(oldTargetForP1, player1Grid, deltaDis1)
            newTargetGrid2,nextCondition, maxAngle = self.updateOneBean(oldTargetForP2, player2Grid, deltaDis2)     
            if newTargetGrid1 == newTargetGrid2 or newTargetGrid1 == player1Grid or newTargetGrid1 == player2Grid or newTargetGrid2 == player1Grid or newTargetGrid2 == player2Grid:
               continue
            if np.mod(loop,50)==0:
                deltaDis1 = random.choice([-3,-2,-1,0,1,2,3])
                deltaDis2 = designValue - deltaDis1
            if loop>1000:
                print(oldTarget1Grid, oldTarget2Grid, player1Grid, player2Grid, designValue)
                break 
            distanceToNew1 = np.linalg.norm(np.array(player1Grid) - np.array(newTargetGrid1), ord=1) + np.linalg.norm(np.array(player2Grid) - np.array(newTargetGrid2), ord=1)
            distanceToNew2 = np.linalg.norm(np.array(player1Grid) - np.array(newTargetGrid2), ord=1) + np.linalg.norm(np.array(player2Grid) - np.array(newTargetGrid1), ord=1)
            if distanceToNew1>distanceToNew2:
                loop = loop+1
                continue
            break
           
        print(loop)
        return newTargetGrid1, newTargetGrid2, nextCondition, player1Grid, player2Grid


class UpdateWorldQuaternary(): #这部分有点难
    def __init__(self, bounds, condition, minDistance, maxDistance):
        self.condition = condition
        self.bounds = bounds
        self.minDistance = minDistance
        self.maxDistance = maxDistance

    def __call__(self, oldTarget1Grid, oldTarget2Grid, player1Grid, player2Grid, designValue):
        condition = copy.deepcopy(self.condition)
        pause = True
        while pause:
            if len(condition) != 0:
                if designValue not in condition:
                    nextCondition = np.random.choice(condition)
                else:
                    nextCondition = designValue

                distance1 = np.linalg.norm(np.array(oldTarget1Grid) - np.array(player1Grid), ord=1) + nextCondition
                distance2 = np.linalg.norm(np.array(oldTarget1Grid) - np.array(player2Grid), ord=1) + nextCondition
                distance3 = np.linalg.norm(np.array(oldTarget2Grid) - np.array(player1Grid), ord=1) + nextCondition
                distance4 = np.linalg.norm(np.array(oldTarget2Grid) - np.array(player2Grid), ord=1) + nextCondition
                [meshGridX, meshGridY] = np.meshgrid(range(self.bounds[0], self.bounds[2] + 1, 1),
                                                     range(self.bounds[1], self.bounds[3] + 1, 1))

                distanceOfPlayer1Grid = abs(meshGridX - player1Grid[0]) + abs(meshGridY - player1Grid[1])
                distanceOfPlayer2Grid = abs(meshGridX - player2Grid[0]) + abs(meshGridY - player2Grid[1])
                distanceOfOldTarget1Grid = abs(meshGridX - oldTarget1Grid[0]) + abs(meshGridY - oldTarget1Grid[1])
                distanceOfOldTarget2Grid = abs(meshGridX - oldTarget2Grid[0]) + abs(meshGridY - oldTarget2Grid[1])
                newTargetGridArea = np.where( (np.logical_or(distanceOfPlayer1Grid == distance1, distanceOfPlayer1Grid == distance3)) & (np.logical_or(distanceOfPlayer2Grid == distance2, distanceOfPlayer2Grid == distance4)) & (distanceOfOldTarget1Grid >= self.minDistance) &(distanceOfOldTarget1Grid <= self.maxDistance) & (distanceOfOldTarget2Grid >= self.minDistance) &(distanceOfOldTarget2Grid <= self.maxDistance))
                if len(newTargetGridArea[0]) != 0 and (distance1 or distance3) != 0 and (distance2 or distance4) != 0: 
                    newTargetGrids = [[meshGridX[newTargetGridArea[0][index]][newTargetGridArea[1][index]],
                                      meshGridY[newTargetGridArea[0][index]][newTargetGridArea[1][index]]]
                                      for index in range(len(newTargetGridArea[0]))]
                    newTargetGrid1 = newTargetGrids[random.randint(0, len(newTargetGrids) - 1)]
                    while True:
                        newTargetGrid2 = newTargetGrids[random.randint(0, len(newTargetGrids) - 1)]
                        if newTargetGrid2 != newTargetGrid1:
                            break

                else:
                    if len(condition) != 0:
                        condition.remove(nextCondition)

            else:
                newTargetGridArea = np.where((distanceOfOldTarget1Grid > self.minDistance) * (distanceOfPlayer1Grid + self.minDistance < self.maxDistance) * (distanceOfOldTarget2Grid > self.minDistance) * (distanceOfPlayer2Grid + self.minDistance < self.maxDistance) == True)

                newTargetGrids = [[meshGridX[newTargetGridArea[0][index]][newTargetGridArea[1][index]],
                                      meshGridY[newTargetGridArea[0][index]][newTargetGridArea[1][index]]]
                                     for index in range(len(newTargetGridArea[0]))]

                newTargetGrid1 = newTargetGrids[random.randint(0, len(newTargetGrids) - 1)]
                while True:
                    newTargetGrid2 = newTargetGrids[random.randint(0, len(newTargetGrids) - 1)]
                    if newTargetGrid2 != newTargetGrid1:
                        break

                nextCondition = "None"
                pause = False
        return newTargetGrid1, newTargetGrid2, nextCondition, player1Grid, player2Grid



def calculateMaxDistanceOfGrid(bounds):
    [meshGridX, meshGridY] = np.meshgrid(range(bounds[0], bounds[2] + 1, 1),
                                         range(bounds[1], bounds[3] + 1, 1))
    allDistance = np.array([abs(meshGridX - bounds[0]) + abs(meshGridY - bounds[1]),
                            abs(meshGridX - bounds[2]) + abs(meshGridY - bounds[1]),
                            abs(meshGridX - bounds[0]) + abs(meshGridY - bounds[3]),
                            abs(meshGridX - bounds[2]) + abs(meshGridY - bounds[3])])
    maxDistance = np.min(allDistance.max(0))
    return maxDistance


def createDesignValues(condition, blockNumber):
    designValues = list()
    for block in range(blockNumber):
        random.shuffle(condition)
        designValues.append(list(condition)) # random list for each loop

    designValues = np.array(designValues).flatten().tolist()
    return designValues


def adjustDesignValues(realCondition, aimConditionIndex, designValues):
    designValuesNotAdjust = np.array(designValues)[:aimConditionIndex]
    designValuesToAdjust = np.array(designValues)[aimConditionIndex:]
    newDesignValues = list()
    newDesignValues = newDesignValues + designValuesNotAdjust.tolist()
    aimCondition = designValues[aimConditionIndex]
    if realCondition == aimCondition:
        newDesignValues = designValues
    else:
        designValuesToAdjust = designValuesToAdjust.tolist()
        try: # if realCondition != None
            realConditionIndex = designValuesToAdjust.index(realCondition)
            designValuesToAdjust[realConditionIndex] = aimCondition
            designValuesToAdjust[0] = realCondition
            newDesignValues = newDesignValues + designValuesToAdjust
        except ValueError:
            designValuesToAdjust[0] = realCondition
            designValues.append(aimCondition)
            newDesignValues = newDesignValues + designValuesToAdjust

    return newDesignValues


class UpdateMap():
    def __init__(self, gridSize, minDistance):
        self.gridSize = gridSize
        self.minDistance = minDistance

    def __call__(self, oldTarget1Grid, oldTarget2Grid, player1Grid, player2Grid, disDiff):

        allGrids = tuple(it.product(range(self.gridSize), range(self.gridSize)))

        excludedGrids = [player1Grid, player2Grid, oldTarget1Grid, oldTarget2Grid]
        possibleGrids = list(filter(lambda x: x not in excludedGrids, allGrids))

        disToOld = min(calGridDis(player1Grid,oldTarget1Grid) + calGridDis(player2Grid,oldTarget2Grid),
            calGridDis(player1Grid,oldTarget2Grid) + calGridDis(player2Grid,oldTarget1Grid))

        disToNew = disToOld + disDiff

        allPossibleGrids = list(it.product(possibleGrids,possibleGrids))
        random.shuffle(allPossibleGrids)

        for grid1, grid2 in allPossibleGrids:
            disToGrid = min(calGridDis(player1Grid,grid1) + calGridDis(player2Grid,grid2),
                calGridDis(player1Grid,grid2) + calGridDis(player2Grid,grid1))

            distanceConstraint = min(calGridDis(grid1,grid2), calGridDis(player1Grid,grid1), calGridDis(player1Grid,grid2), calGridDis(player2Grid,grid1), calGridDis(player2Grid,grid2))

            if (disToGrid == disToNew) and (calGridDis(grid1,grid2) >= self.minDistance) and (distanceConstraint >= 2):
                return grid1, grid2, disDiff
                break
       
        randomGrid1, randomGrid2 = random.choice(allPossibleGrids)
        return randomGrid1, randomGrid2, None

class UpdateMapWithRejectSample():
    def __init__(self, gridSize, minDistance, conditionList):
        self.gridSize = gridSize
        self.minDistance = minDistance
        self.conditionList = conditionList

    def __call__(self, oldTarget1Grid, oldTarget2Grid, player1Grid, player2Grid, disDiff):

        allGrids = set(it.product(range(self.gridSize), range(self.gridSize)))

        excludedGrids = set([player1Grid, player2Grid, oldTarget1Grid, oldTarget2Grid])
        possibleGrids = allGrids - excludedGrids

        allPossibleGrids = list(it.combinations(possibleGrids,2))

        random.shuffle(allPossibleGrids)

        disToOld = min(calGridDis(player1Grid,oldTarget1Grid) + calGridDis(player2Grid,oldTarget2Grid),
            calGridDis(player1Grid,oldTarget2Grid) + calGridDis(player2Grid,oldTarget1Grid))

        conditionList = self.conditionList[:]

        pause = True
        while pause:
            if len(conditionList) != 0:
                if disDiff not in conditionList: # diff = None
                    disDiff = np.random.choice(conditionList)

                disToNew = disToOld + disDiff

                for grid1, grid2 in allPossibleGrids:
                    disToGrid = min(calGridDis(player1Grid,grid1) + calGridDis(player2Grid,grid2),
                        calGridDis(player1Grid,grid2) + calGridDis(player2Grid,grid1))

                    disBetweenOldAndNew = min(calGridDis(oldTarget1Grid,grid1) + calGridDis(oldTarget2Grid,grid2), calGridDis(oldTarget1Grid,grid2) + calGridDis(oldTarget2Grid,grid1))

                    distanceBetweenAnyTwoBeans = min(calGridDis(grid1,grid2), calGridDis(player1Grid,grid1), calGridDis(player1Grid,grid2), calGridDis(player2Grid,grid1), calGridDis(player2Grid,grid2), calGridDis(oldTarget1Grid,grid1), calGridDis(oldTarget1Grid,grid2),calGridDis(oldTarget2Grid,grid1), calGridDis(oldTarget2Grid,grid2))

                    if (disToGrid == disToNew) and (disBetweenOldAndNew >= self.minDistance) and (distanceBetweenAnyTwoBeans >= 2):
                        # print('condition success:', disDiff)
                        return grid1, grid2, disDiff
                        break
                        pause = False

                print('Condition generate failed:', disDiff)
                conditionList.remove(disDiff) #

            else: # random sample if unable to generate a condition from conditionList
                newGrid1, newGrid2 = random.choice(allPossibleGrids)
                nextCondition = "None"
                pause = False
                return newGrid1, newGrid2, nextCondition


if __name__ == '__main__':
    gridSize = 15
    allDisDiffConditions = [-5, -3, -1, 0, 1, 3, 5]
    minDistance = max(allDisDiffConditions) + 1
    updateMap = UpdateMapWithRejectSample(gridSize, minDistance,allDisDiffConditions)

    player1Grid = (4, 4)
    player2Grid = (10, 10)
    oldTargetGrid = (4, 10)
    oldTarget2Grid = (10, 4)

    disDiff = random.choice(allDisDiffConditions)
    grid1, grid2, disDiff = updateMap(player1Grid, player2Grid, oldTargetGrid, oldTarget2Grid, disDiff)
    print(grid1, grid2, disDiff)













