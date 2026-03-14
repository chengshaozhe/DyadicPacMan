import random
import numpy as np
import copy
from collections import Counter
import math
import matplotlib.pyplot as plt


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
#计算向量的目的是为了获得目标格子与玩家之间的相对位置信息。在游戏或其他应用中，向量可以提供有关两个位置之间的方向和距离的重要信息。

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
        #np.where返回满足条件的target1格子
        target1GridIndex = random.randint(0, len(target1GridArea[0]) - 1)
        #target1GridArea[0]表示符合条件的格子对应的横坐标，len(target1GridArea[0])表示横坐标的个数，因为Python索引从0开始，如果数组中有N个元素，那么索引的范围是从0到N-1
        target1Grid = tuple([meshGridX[target1GridArea[0][target1GridIndex]][target1GridArea[1][target1GridIndex]], meshGridY[target1GridArea[0][target1GridIndex]][target1GridArea[1][target1GridIndex]]])
        #获取目标格子的横纵坐标并存储在target1Grid中，我理解这个过程，但是不理解meshGridX里面为啥要有纵坐标
        #target1Grid = tuple([meshGridX[target1GridArea[0][target1GridIndex]], meshGridY[target1GridArea[1][target1GridIndex]])或许这样写有问题吗
        distanceOfTarget1Grid = abs(meshGridX - target1Grid[0]) + abs(meshGridY - target1Grid[1])

        target2GridArea = np.where((distanceOfPlayerGrid > minDistanceBetweenGrids) * (distanceOfTarget1Grid > minDistanceBetweenGrids) * (distanceOfTarget1Grid < maxDistanceBerweenGrids) == True)
        target2GridIndex = random.randint(0, len(target2GridArea[0]) - 1)
        target2Grid = tuple([meshGridX[target2GridArea[0][target2GridIndex]][target2GridArea[1][target2GridIndex]], meshGridY[target2GridArea[0][target2GridIndex]][target2GridArea[1][target2GridIndex]]])

        vectorBetweenTarget1AndPlayer = np.array(target2Grid) - np.array(playerGrid)  #这里谁减谁的逻辑没看懂，计算玩家之间的相对位置关系？
        vectorBetweenTarget2AndPlayer = np.array(target1Grid) - np.array(playerGrid)
        vectorBetweenTarget1AndPlayer2 = np.array(target2Grid) - np.array(player2Grid)
        vectorBetweenTarget2AndPlayer2 = np.array(target1Grid) - np.array(player2Grid)
        angle1 = computeAngleBetweenTwoVectors(vectorBetweenTarget1AndPlayer, vectorBetweenTarget2AndPlayer)
        angle2 = computeAngleBetweenTwoVectors(vectorBetweenTarget1AndPlayer2, vectorBetweenTarget2AndPlayer2)
        return target1Grid, target2Grid, playerGrid, player2Grid, angle1, angle2


'''
class InitialWorldQuaternary():
     
    def __init__(self, bounds):
        self.bounds = bounds

    def __call__(self, minDistanceBetweenGrids, maxDistanceBetweenGrids): #这个minDistanceBetweenGrids要不要重新定义哇，原来是max(condition)+1，在runExperiment中
        playerGrid = (random.randint(self.bounds[0], self.bounds[2]),
                      random.randint(self.bounds[1], self.bounds[3]))
       #player2Grid = (self.bounds[2] - playerGrid[0],self.bounds[3] - playerGrid[1]) 这样表示横坐标对称，但纵坐标位置可变
        player2Grid = (self.bounds[2] - playerGrid[0], self.bounds[3] - playerGrid[1])

        [meshGridX, meshGridY] = np.meshgrid(range(self.bounds[0], self.bounds[2] + 1, 1),  # range(from,to,step),to中一般不包含对应的数据，所以要+1
                                             range(self.bounds[1], self.bounds[3] + 1, 1))
        distanceOfPlayer1Grid = abs(meshGridX - playerGrid[0]) + abs(meshGridY - playerGrid[1])
        distanceOfPlayer2Grid = abs(meshGridX - player2Grid[0]) + abs(meshGridY - player2Grid[1])
        distanceOfPlayerGrid = abs(meshGridX - playerGrid[0]) + abs(meshGridY - playerGrid[1]) + abs(meshGridX - player2Grid[0]) + abs(meshGridY - player2Grid[1])

        targetA1GridArea = np.where(distanceOfPlayerGrid > minDistanceBetweenGrids)
        # np.where返回满足条件的target1格子
        targetA1GridIndex = random.randint(0, len(targetA1GridArea[0]) - 1)
        # target1GridArea[0]表示符合条件的格子对应的横坐标，len(target1GridArea[0])表示横坐标的个数，因为Python索引从0开始，如果数组中有N个元素，那么索引的范围是从0到N-1
        targetA1Grid = tuple([meshGridX[targetA1GridArea[0][targetA1GridIndex]][targetA1GridArea[1][targetA1GridIndex]],
                             meshGridY[targetA1GridArea[0][targetA1GridIndex]][targetA1GridArea[1][targetA1GridIndex]]])
        # 获取目标格子的横纵坐标并存储在target1Grid中，我理解这个过程，但是不理解meshGridX里面为啥要有纵坐标
        # target1Grid = tuple([meshGridX[target1GridArea[0][target1GridIndex]], meshGridY[target1GridArea[1][target1GridIndex]])或许这样写有问题吗
        distanceOfTargetA1Grid = abs(meshGridX - targetA1Grid[0]) + abs(meshGridY - targetA1Grid[1])

        targetB1GridArea = np.where(
            (distanceOfPlayerGrid > minDistanceBetweenGrids) * (distanceOfTargetA1Grid > minDistanceBetweenGrids) * (
                        distanceOfTargetA1Grid < maxDistanceBetweenGrids) == True)
        targetB1GridIndex = random.randint(0, len(targetB1GridArea[0]) - 1)
        targetB1Grid = tuple([meshGridX[targetB1GridArea[0][targetB1GridIndex]][targetB1GridArea[1][targetB1GridIndex]],
                             meshGridY[targetB1GridArea[0][targetB1GridIndex]][targetB1GridArea[1][targetB1GridIndex]]])
        targetA2Grid = (self.bounds[2] - targetA1Grid[0], self.bounds[3] - targetA1Grid[1])
        targetB2Grid = (self.bounds[2] - targetB1Grid[0], self.bounds[3] - targetB1Grid[1])
        
        playerGrid not in (targetA1Grid, targetA2Grid, targetB1Grid, targetB2Grid)
        player2Grid not in (targetA1Grid, targetA2Grid, targetB1Grid, targetB2Grid)

        return targetA1Grid, targetA2Grid, targetB1Grid, targetB2Grid, playerGrid, player2Grid
'''   

    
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
    

'''
        targetA1GridArea = np.where(distanceOfPlayerGrid > minDistanceBetweenGrids)
        targetA1GridIndex = random.randint(0, len(targetA1GridArea[0]) - 1)
        targetA1Grid = tuple([meshGridX[targetA1GridArea[0][targetA1GridIndex]][targetA1GridArea[1][targetA1GridIndex]], meshGridY[targetA1GridArea[0][targetA1GridIndex]][targetA1GridArea[1][targetA1GridIndex]]])
        distanceOfTargetA1Grid = abs(meshGridX - targetA1Grid[0]) + abs(meshGridY - targetA1Grid[1])

        # 寻找满足B1与A1横坐标相同的点
        matchingB1GridArea = np.where((distanceOfPlayerGrid > minDistanceBetweenGrids) * (distanceOfTargetA1Grid > minDistanceBetweenGrids) * (distanceOfTargetA1Grid < maxDistanceBetweenGrids) * (meshGridX == targetA1Grid[0]))

        if matchingB1GridArea[0].size > 0:
            targetB1GridIndex = random.randint(0, matchingB1GridArea[0].size - 1)
            targetB1Grid = tuple([meshGridX[matchingB1GridArea[0][targetB1GridIndex]][0], meshGridY[matchingB1GridArea[1][targetB1GridIndex]][0]])
        else:
            targetB1Grid = None

        # 寻找满足B2与A1纵坐标相同的点
        matchingB2GridArea = np.where((distanceOfPlayerGrid > minDistanceBetweenGrids) * (distanceOfTargetA1Grid > minDistanceBetweenGrids) * (distanceOfTargetA1Grid < maxDistanceBetweenGrids) * (meshGridY == targetA1Grid[1]))

        if matchingB2GridArea[1].size > 0:
            targetB2GridIndex = random.randint(0, matchingB2GridArea[1].size - 1)
            targetB2Grid = tuple([meshGridX[matchingB2GridArea[0][0]][matchingB2GridArea[1][targetB2GridIndex]], meshGridY[matchingB2GridArea[0][0]][matchingB2GridArea[1][targetB2GridIndex]]])
        else:
            # 未找到满足条件的 targetB2
            targetB2Grid = None

        # 寻找满足A2与B2横坐标相同的点
        matchingA2GridArea = None
        if targetB1Grid is not None and targetB2Grid is not None:
           matchingA2GridArea = np.where((distanceOfPlayerGrid > minDistanceBetweenGrids) * (distanceOfTargetA1Grid > minDistanceBetweenGrids) * (distanceOfTargetA1Grid < maxDistanceBetweenGrids) * (meshGridX == targetB1Grid[0]) *  (meshGridY == targetB2Grid[1]))

        if matchingA2GridArea[0].size > 0:
           targetA2GridIndex = random.randint(0, matchingA2GridArea[0].size - 1)
           targetA2Grid = tuple([meshGridX[matchingA2GridArea[0][targetA2GridIndex]][0], meshGridY[matchingA2GridArea[1][targetA2GridIndex]][0]])
        else:
           targetA2Grid = None
           return targetA1Grid, targetA2Grid, targetB1Grid, targetB2Grid, playerGrid, player2Grid
'''

'''
             # 计算 targetA2 与 targetB1 纵坐标相同
        if targetB1Grid is not None:
            matchingA2GridAreaY = np.where(meshGridY == targetB1Grid[1])
            matchingA2GridY = meshGridY[matchingA2GridAreaY]
            matchingA2GridX = meshGridX[matchingA2GridAreaY]
        else:
            matchingA2GridY = np.array([])
            matchingA2GridX = np.array([])

        # 计算 targetA2 与 targetB2 横坐标相同
        if targetB2Grid is not None:
            matchingA2GridAreaX = np.where(meshGridX == targetB2Grid[0])
            matchingA2GridX = meshGridX[matchingA2GridAreaX]
            matchingA2GridY = meshGridY[matchingA2GridAreaX]
        else:
            matchingA2GridX = np.array([])
            matchingA2GridY = np.array([])

        # 获取满足条件的 targetA2 坐标
        if matchingA2GridY.size > 0 and matchingA2GridX.size > 0:
            randomA2Y = random.choice(matchingA2GridY)
            randomA2X = random.choice(matchingA2GridX)
            targetA2Grid = (randomA2X, randomA2Y)
        else:
            # 未找到满足条件的 targetA2
            targetA2Grid = None
            '''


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

#                distance = np.linalg.norm(np.array(oldTargetGrid) - np.array(playerGrid), ord=1) + nextCondition
##                distance = np.linalg.norm(np.array(oldTargetGrid) - np.array(playerGrid), ord=1) + np.linalg.norm(np.array(oldTargetGrid) - np.array(player2Grid), ord=1)  +  nextCondition
#                [meshGridX, meshGridY] = np.meshgrid(range(self.bounds[0], self.bounds[2] + 1, 1),
#                                                     range(self.bounds[1], self.bounds[3] + 1, 1))
#                distanceOfPlayerGrid = abs(meshGridX - playerGrid[0]) + abs(meshGridY - playerGrid[1]) + abs(
#                    meshGridX - player2Grid[0]) + abs(meshGridY - player2Grid[1])
#
#                distanceOfPlayerGrid = abs(meshGridX - playerGrid[0]) + abs(meshGridY - playerGrid[1])
##                distanceOfOldTargetGrid = abs(meshGridX - oldTargetGrid[0]) + abs(meshGridY - oldTargetGrid[1])
#
#                newTargetGridAreaIndex = np.where((distanceOfPlayerGrid == distance) * (
#                    distanceOfOldTargetGrid >= self.minDistance) * (
#                    distanceOfOldTargetGrid <= self.maxDistance) == True)
#                print(newTargetGridAreaIndex)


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


        # distribute distance shuffle
        deltaDis1 = int(designValue/2)  #将字符串与整数进行除法操作
        deltaDis2 = designValue - deltaDis1

        # 通过计算哪种组合距离最短，把原有的那类豆子分给p1 p2
        distance1 = np.linalg.norm(np.array(oldTarget1Grid) - np.array(player1Grid), ord=1) + np.linalg.norm(np.array(oldTarget2Grid) - np.array(player2Grid), ord=1)
        distance2 = np.linalg.norm(np.array(oldTarget1Grid) - np.array(player2Grid), ord=1) + np.linalg.norm(np.array(oldTarget2Grid) - np.array(player1Grid), ord=1)
        if distance1 > distance2:
            oldTargetForP1 = oldTarget1Grid
            oldTargetForP2 = oldTarget2Grid
        else:
            oldTargetForP1 = oldTarget2Grid
            oldTargetForP2 = oldTarget1Grid
        loop = 0
        while True:

            newTargetGrid1,nextCondition, maxAngle = self.updateOneBean(oldTargetForP1, player1Grid, deltaDis1)
            newTargetGrid2,nextCondition, maxAngle = self.updateOneBean(oldTargetForP2, player2Grid, deltaDis2)     
            if newTargetGrid1 == newTargetGrid2 or newTargetGrid1 == player1Grid or newTargetGrid1 == player2Grid or newTargetGrid2 == player1Grid or newTargetGrid2 == player2Grid:
               continue
            #检查 newTargetGrid1-P1 newTargetGrid2-p2是不是最近距离组合，以及其他距离限制条件
            #p1o1 = np.linalg.norm(np.array(player1Grid) - np.array(oldTarget1Grid), ord=1)
            #p2o2 = np.linalg.norm(np.array(player2Grid) - np.array(oldTarget2Grid), ord=1)
            #p1n1 = np.linalg.norm(np.array(player1Grid) - np.array(newTargetGrid1), ord=1)
            #p2n2 = np.linalg.norm(np.array(player2Grid) - np.array(newTargetGrid2), ord=1)
            #p1n2 = np.linalg.norm(np.array(player1Grid) - np.array(newTargetGrid2), ord=1)
            #p2n1 = np.linalg.norm(np.array(player2Grid) - np.array(newTargetGrid1), ord=1)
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
            # if distanceToNew1<=self.minDistance or distanceToNew1>self.maxDistance:
            #     continue
            # if distanceToNew2<=self.minDistance or distanceToNew1>self.maxDistance:
            #     continue
            # newTargetGridArea1Index = np.where((distanceToNew1 > self.minDistance) * (distanceToNew1 + self.minDistance < self.maxDistance) == True)
            # newTargetGridArea2Index = np.where((distanceToNew1 > self.minDistance) * (distanceToNew1 + self.minDistance < self.maxDistance) == True)
            break
           
        print(loop)
        return newTargetGrid1, newTargetGrid2, nextCondition, player1Grid, player2Grid


class UpdateWorldQuaternary(): #这部分也有点难看懂了
    def __init__(self, bounds, condition, minDistance, maxDistance):
        self.condition = condition
        self.bounds = bounds
        self.minDistance = minDistance
        self.maxDistance = maxDistance
        # self.updatePlayerPosition = updatePlayerPosition
        # 玩家的位置不需要刷新所以去掉了updatePlayerPosition

    def __call__(self, oldTarget1Grid, oldTarget2Grid, player1Grid, player2Grid, designValue):
        #Trial中未被选择的是一个oldGrid列表
        condition = copy.deepcopy(self.condition)
        pause = True
      #  selfPosUpdataForOnce = True 不需要更新还要这句吗？
        while pause:
            #以上在控制玩家的位置，不刷新最好办，刷新——两人都刷新，刷新——随机一人刷新，三版都写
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

                #判断新目标格子的位置可以有哪些，有点没看懂这个if
                #gridarea表示所有符合情况的格子，index表示检索其中部分横坐标，area表示按照检索的横坐标对应的条件存储坐标
                if len(newTargetGridArea[0]) != 0 and (distance1 or distance3) != 0 and (distance2 or distance4) != 0: #oldtarget只有一个，但是player有两个，所以按理说应该有两个distance，为什么这里只用了一个？可能的原因是他们去往同一个目标，所以在没有刷新位置之前，oldtarget和playergrid都只有一个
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
    #bounds是一个包含四个元素的列表，分别表示左下角和右上角的坐标，即[left, bottom, right, top]
    #range(start, stop, step) 函数生成一个范围，包括 start 值，但不包括 stop 值
    allDistance = np.array([abs(meshGridX - bounds[0]) + abs(meshGridY - bounds[1]),
                            abs(meshGridX - bounds[2]) + abs(meshGridY - bounds[1]),
                            abs(meshGridX - bounds[0]) + abs(meshGridY - bounds[3]),
                            abs(meshGridX - bounds[2]) + abs(meshGridY - bounds[3])])
    maxDistance = np.min(allDistance.max(0))
    #alldistance中按照行计算最大值，取所有最大值中的最小值（这么限定的原因是什么？？？）
    return maxDistance


def createDesignValues(condition, blockNumber):
    designValues = list()
    for block in range(blockNumber):
        random.shuffle(condition)
        designValues.append(condition)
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
        try:
            realConditionIndex = designValuesToAdjust.index(realCondition)
            designValuesToAdjust[realConditionIndex] = aimCondition
            designValuesToAdjust[0] = realCondition
            newDesignValues = newDesignValues + designValuesToAdjust
        except ValueError:
            designValuesToAdjust[0] = realCondition
            designValues.append(aimCondition)
            newDesignValues = newDesignValues + designValuesToAdjust
    return newDesignValues


# def adjustDesignValues(realCondition, aimConditionIndex, designValues):
#     designValuesNotAdjust = np.array(designValues)[:aimConditionIndex]
#     designValuesToAdjust = np.array(designValues)[aimConditionIndex:]
#     newDesignValues = list()
#     newDesignValues = newDesignValues + designValuesNotAdjust.tolist()
#     aimCondition = designValues[aimConditionIndex]
#     a = Counter(designValues)
#     print(a)
#     if realCondition == aimCondition:
#         newDesignValues = designValues
#     else:
#         realConditionIndex = np.where(designValuesToAdjust == realCondition)
#         if len(realConditionIndex) != 0:
#             t = realConditionIndex[0]
#             designValuesToAdjust[realConditionIndex[0]] = aimCondition
#             designValuesToAdjust[0] = realCondition
#             newDesignValues = newDesignValues + designValuesToAdjust.tolist()
#         else:
#             designValuesToAdjust[0] = realCondition
#             designValues = designValuesToAdjust.tolist()
#             designValues.append(aimCondition)
#             newDesignValues = newDesignValues + designValuesToAdjust
#     return newDesignValues
