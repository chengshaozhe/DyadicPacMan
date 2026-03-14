import numpy as np
import pygame as pg
from pygame import time
import collections as co
import pickle
import os


def calculateGridDis(grid1, grid2):
    gridDis = np.linalg.norm(np.array(grid1) - np.array(grid2), ord=1)
    return gridDis


def inferGoal(currentGrid, aimGrid, targetGridA, targetGridB):
    disToTargetA = calculateGridDis(currentGrid, targetGridA)
    disToTargetB = calculateGridDis(currentGrid, targetGridB)
    aimGridToTargetA = calculateGridDis(aimGrid, targetGridA)
    aimGridToTargetB = calculateGridDis(aimGrid, targetGridB)
    effortToTargetA = disToTargetA - aimGridToTargetA
    effortToTargetB = disToTargetB - aimGridToTargetB
    if effortToTargetA > effortToTargetB:
        goal = 1
    elif effortToTargetA < effortToTargetB:
        goal = 2
    else:
        goal = 0
    return goal


def inferJointGoal(currentGrid, aimGrid, currentGrid2, aimGrid2,targetGridA, targetGridB):
    disToTargetA = calculateGridDis(currentGrid, targetGridA) + calculateGridDis(currentGrid2, targetGridA)
    disToTargetB = calculateGridDis(currentGrid, targetGridB) + calculateGridDis(currentGrid2, targetGridB)
    aimGridToTargetA = calculateGridDis(aimGrid, targetGridA) + calculateGridDis(aimGrid2, targetGridA)
    aimGridToTargetB = calculateGridDis(aimGrid, targetGridB) + calculateGridDis(aimGrid2, targetGridB)
    effortToTargetA = disToTargetA - aimGridToTargetA
    effortToTargetB = disToTargetB - aimGridToTargetB
    if effortToTargetA > effortToTargetB:
        goal = 1
    elif effortToTargetA < effortToTargetB:
        goal = 2
    else:
        goal = 0
    return goal

def checkEaten(bean1Grid, bean2Grid, humanGrid):
    if np.linalg.norm(np.array(humanGrid) - np.array(bean1Grid), ord=1) == 0:
        eatenFlag = [True, False]
    elif np.linalg.norm(np.array(humanGrid) - np.array(bean2Grid), ord=1) == 0:
        eatenFlag = [False, True]
    else:
        eatenFlag = [False, False]
    return eatenFlag


def checkEatenDyadic(bean1Grid, bean2Grid, humanGrid, human2Grid):
    if np.linalg.norm(np.array(humanGrid) - np.array(bean1Grid), ord=1) == 0 and np.linalg.norm(np.array(human2Grid) - np.array(bean1Grid), ord=1) == 0:
        eatenFlag = [True, False]
    elif np.linalg.norm(np.array(humanGrid) - np.array(bean2Grid), ord=1) == 0 and np.linalg.norm(np.array(human2Grid) - np.array(bean2Grid), ord=1) == 0:
        eatenFlag = [False, True]
    else:
        eatenFlag = [False, False]
    return eatenFlag

def checkTerminationOfTrial(action, eatenFlag):
    if np.any(eatenFlag) == True or action == pg.QUIT:
        pause = False
    else:
        pause = True
    return pause


class Trial():
    def __init__(self, controller, drawNewState, checkBoundary):
        self.controller = controller
        self.drawNewState = drawNewState
        self.checkBoundary = checkBoundary

    def __call__(self, bean1Grid, bean2Grid, playerGrid):
        initialPlayerGrid = playerGrid
        reactionTime = list()
        actionList = list()
        goalList = list()
        trajectory = [initialPlayerGrid]
        stepCount = 0
        results = co.OrderedDict()

        pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT])
        self.drawNewState(bean1Grid, bean2Grid, initialPlayerGrid)

        realPlayerGrid = initialPlayerGrid
        pause = True
        initialTime = time.get_ticks()
        while pause:
            playerGrid, action = self.controller(bean1Grid, bean2Grid, realPlayerGrid)
            reactionTime.append(time.get_ticks() - initialTime)
            stepCount = stepCount + 1

            goal = inferGoal(trajectory[-1], playerGrid, bean1Grid, bean2Grid)
            goalList.append(goal)
            eatenFlag = checkEaten(bean1Grid, bean2Grid, playerGrid)
            realPlayerGrid = self.checkBoundary(playerGrid)
            self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid)

            trajectory.append(list(realPlayerGrid))
            actionList.append(action)
            pause = checkTerminationOfTrial(action, eatenFlag)
        pg.event.set_blocked([pg.KEYDOWN, pg.KEYUP])
        results["bean1GridX"] = bean1Grid[0]
        results["bean1GridY"] = bean1Grid[1]
        results["bean2GridX"] = bean2Grid[0]
        results["bean2GridY"] = bean2Grid[1]
        results["playerGridX"] = initialPlayerGrid[0]
        results["playerGridY"] = initialPlayerGrid[1]
        results["reactionTime"] = str(reactionTime)
        results["trajectory"] = str(trajectory)
        results["aimAction"] = str(actionList)
        results["goal"] = str(goalList)
        if True in eatenFlag:
            results["beanEaten"] = eatenFlag.index(True) + 1
            oldGrid = eval('bean' + str(eatenFlag.index(False) + 1) + 'Grid')
        else:
            results["beanEaten"] = 0
            oldGrid = None
        return results, oldGrid, playerGrid

def playerPosUpdata(playerPosition, action):
    newPlayerGrid = tuple(np.add(playerPosition, action))
    return newPlayerGrid

def maxmumGoal(target1, target2, player1, player2):
    dis1 = calculateGridDis(target1,player1) + calculateGridDis(target1,player2)
    dis2 = calculateGridDis(target2,player1) + calculateGridDis(target2,player2)
    if dis1 == dis2:
        return 0, dis1
    elif dis1 > dis2:
        return 2, dis2
    elif dis1 < dis2:
        return 1, dis1
    
class TrialDyadic():
    def __init__(self, controller, drawNewState, checkBoundary, keyPressInterval):
        self.controller = controller
        self.drawNewState = drawNewState
        self.checkBoundary = checkBoundary
        self.keyPressInterval = keyPressInterval

    def __call__(self, bean1Grid, bean2Grid, player1Grid, player2Grid):
        initialPlayerGrid1 = player1Grid
        initialPlayerGrid2 = player2Grid
        reactionTime1 = list()
        reactionTime2 = list()
        actionList1 = list()
        actionList2 = list()
        goalList1 = list()
        goalList2 = list()
        jointGoalList = list()
        actorIndexList = list()
        totalRTList = list()
        totalActionList = list()

        trajectory1 = [initialPlayerGrid1]
        trajectory2 = [initialPlayerGrid2]
        stepCount = 0
        results = co.OrderedDict()

        pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT])
        self.drawNewState(bean1Grid, bean2Grid, initialPlayerGrid1, initialPlayerGrid2)

        realPlayerGrid1 = initialPlayerGrid1
        realPlayerGrid2 = initialPlayerGrid2
        pause = True
        initialTime = time.get_ticks()
        bestBean, leastStep = maxmumGoal(bean1Grid, bean2Grid, initialPlayerGrid1, initialPlayerGrid2)
        while pause:
            action, actorIndex = self.controller(bean1Grid, bean2Grid)
            rt = time.get_ticks() - initialTime
            if actorIndex == 0:
                if len(reactionTime1)>0:
                    if rt-reactionTime1[-1]<self.keyPressInterval:
                        continue
                player1Grid = playerPosUpdata(realPlayerGrid1, action)
                player2Grid = realPlayerGrid2
                reactionTime1.append(rt)
                goal = inferGoal(trajectory1[-1], player1Grid, bean1Grid, bean2Grid)
                goalList1.append(goal)
                actionList1.append(action)
            elif actorIndex == 1:
                if len(reactionTime2)>0:
                    if rt-reactionTime2[-1]<self.keyPressInterval:
                        continue
                player1Grid = realPlayerGrid1
                player2Grid = playerPosUpdata(realPlayerGrid2, action)
                reactionTime2.append(rt)
                goal = inferGoal(trajectory2[-1], player2Grid, bean1Grid, bean2Grid)
                goalList2.append(goal)
                actionList2.append(action)
            jointGoal = inferJointGoal(trajectory1[-1], player1Grid, trajectory2[-1], player2Grid, bean1Grid, bean2Grid)
            jointGoalList.append(jointGoal)
            stepCount = stepCount + 1
            eatenFlag = checkEatenDyadic(bean1Grid, bean2Grid, player1Grid, player2Grid)
            realPlayerGrid1 = self.checkBoundary(player1Grid)
            realPlayerGrid2 = self.checkBoundary(player2Grid)
            self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid1, realPlayerGrid2)
            actorIndexList.append(actorIndex)
            totalRTList.append(rt)
            totalActionList.append(action)
            trajectory1.append(list(realPlayerGrid1))
            trajectory2.append(list(realPlayerGrid2))
            pause = checkTerminationOfTrial(action, eatenFlag)
        pg.event.set_blocked([pg.KEYDOWN, pg.KEYUP])
        results["bean1GridX"] = bean1Grid[0]
        results["bean1GridY"] = bean1Grid[1]
        results["bean2GridX"] = bean2Grid[0]
        results["bean2GridY"] = bean2Grid[1]
        results["player1GridX"] = initialPlayerGrid1[0]
        results["player1GridY"] = initialPlayerGrid1[1]
        results["player2GridX"] = initialPlayerGrid2[0]
        results["player2GridY"] = initialPlayerGrid2[1]
        results["player1reactionTime"] = str(reactionTime1)
        results["player2reactionTime"] = str(reactionTime2)
        results["player1trajectory"] = str(trajectory1)
        results["player2trajectory"] = str(trajectory2)
        results["player1aimAction"] = str(actionList1)
        results["player2aimAction"] = str(actionList2)
        results["player1goal"] = str(goalList1)
        results["player2goal"] = str(goalList2)
        results["jointGoal"] = str(jointGoalList)
        results["actorIndexList"] = str(actorIndexList)
        results["totalRTList"] = str(totalRTList)
        results["totalActionList"] = str(totalActionList)
        results["bestGoal"] = str(bestBean)
        results["leastStep"] = str(leastStep)
        results["realStep"] = str(len(actionList1)+len(actionList2))
        performanceTrialStep = len(actionList1)+len(actionList2)
        realTrialStep = leastStep
        if True in eatenFlag:
#            pg.time.wait(1000)
            results["beanEaten"] = eatenFlag.index(True) + 1
            oldGrid = eval('bean' + str(eatenFlag.index(False) + 1) + 'Grid')
        else:
            results["beanEaten"] = 0
            oldGrid = None
        return results, oldGrid, realPlayerGrid1, realPlayerGrid2, performanceTrialStep, realTrialStep


class TrialDyadicSyn():
    def __init__(self, controller, drawNewState, checkBoundary, keyPressInterval):
        self.controller = controller
        self.drawNewState = drawNewState
        self.checkBoundary = checkBoundary
        self.keyPressInterval = keyPressInterval

    def __call__(self, bean1Grid, bean2Grid, player1Grid, player2Grid):
        initialPlayerGrid1 = player1Grid
        initialPlayerGrid2 = player2Grid
        reactionTime1 = list()
        reactionTime2 = list()
        actionList1 = list()
        actionList2 = list()
        goalList1 = list()
        goalList2 = list()
        jointGoalList = list()
        actorIndexList = list()
        totalRTList = list()
        totalActionList = list()

        trajectory1 = [initialPlayerGrid1]
        trajectory2 = [initialPlayerGrid2]
        stepCount = 0
        results = co.OrderedDict()

        pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT])
        self.drawNewState(bean1Grid, bean2Grid, initialPlayerGrid1, initialPlayerGrid2)

        realPlayerGrid1 = initialPlayerGrid1
        realPlayerGrid2 = initialPlayerGrid2
        pause = True
        initialTime = time.get_ticks()
        bestBean, leastStep = maxmumGoal(bean1Grid, bean2Grid, initialPlayerGrid1, initialPlayerGrid2)
        while pause:
            keyWaiting = True
            actor1Press = False
            actor2Press = False
            while keyWaiting:
                action, actorIndex = self.controller(bean1Grid, bean2Grid)
                rt = time.get_ticks() - initialTime
                if calculateGridDis(realPlayerGrid1,bean1Grid) == 0 or calculateGridDis(realPlayerGrid1,bean2Grid) == 0:
                    actor1Press = True
                if calculateGridDis(realPlayerGrid2,bean1Grid) == 0 or calculateGridDis(realPlayerGrid2,bean2Grid) == 0:
                    actor2Press = True

                if actorIndex == 0:
                    if len(reactionTime1)>0:
                        if rt-reactionTime1[-1]<self.keyPressInterval:
                            continue
                    player1Grid = playerPosUpdata(realPlayerGrid1, action)
                    reactionTime1.append(rt)
                    goal = inferGoal(trajectory1[-1], player1Grid, bean1Grid, bean2Grid)
                    goalList1.append(goal)
                    actionList1.append(action)
                    actor1Press = True
                elif actorIndex == 1:
                    if len(reactionTime2)>0:
                        if rt-reactionTime2[-1]<self.keyPressInterval:
                            continue
                    player2Grid = playerPosUpdata(realPlayerGrid2, action)
                    reactionTime2.append(rt)
                    goal = inferGoal(trajectory2[-1], player2Grid, bean1Grid, bean2Grid)
                    goalList2.append(goal)
                    actionList2.append(action)
                    actor2Press = True
                actorIndexList.append(actorIndex)

                totalRTList.append(rt)
                totalActionList.append(action)
                if actor1Press and actor2Press:
                    keyWaiting = False
            
            jointGoal = inferJointGoal(trajectory1[-1], player1Grid, trajectory2[-1], player2Grid, bean1Grid, bean2Grid)
            jointGoalList.append(jointGoal)
            stepCount = stepCount + 1
            eatenFlag = checkEatenDyadic(bean1Grid, bean2Grid, player1Grid, player2Grid)
            realPlayerGrid1 = self.checkBoundary(player1Grid)
            realPlayerGrid2 = self.checkBoundary(player2Grid)
            self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid1, realPlayerGrid2)
            trajectory1.append(list(realPlayerGrid1))
            trajectory2.append(list(realPlayerGrid2))
            pause = checkTerminationOfTrial(action, eatenFlag)
        pg.event.set_blocked([pg.KEYDOWN, pg.KEYUP])
        results["bean1GridX"] = bean1Grid[0]
        results["bean1GridY"] = bean1Grid[1]
        results["bean2GridX"] = bean2Grid[0]
        results["bean2GridY"] = bean2Grid[1]
        results["player1GridX"] = initialPlayerGrid1[0]
        results["player1GridY"] = initialPlayerGrid1[1]
        results["player2GridX"] = initialPlayerGrid2[0]
        results["player2GridY"] = initialPlayerGrid2[1]
        results["player1reactionTime"] = str(reactionTime1)
        results["player2reactionTime"] = str(reactionTime2)
        results["player1trajectory"] = str(trajectory1)
        results["player2trajectory"] = str(trajectory2)
        results["player1aimAction"] = str(actionList1)
        results["player2aimAction"] = str(actionList2)
        results["player1goal"] = str(goalList1)
        results["player2goal"] = str(goalList2)
        results["jointGoal"] = str(jointGoalList)
        results["actorIndexList"] = str(actorIndexList)
        results["totalRTList"] = str(totalRTList)
        results["totalActionList"] = str(totalActionList)
        results["bestGoal"] = str(bestBean)
        results["leastStep"] = str(leastStep)
        results["realStep"] = str(len(actionList1)+len(actionList2))
        performanceTrialStep = len(actionList1)+len(actionList2)
        realTrialStep = leastStep
        results["moreStepsTaken"] = str(performanceTrialStep - leastStep)
        if True in eatenFlag:
#            pg.time.wait(1000)
            results["beanEaten"] = eatenFlag.index(True) + 1
            oldGrid = eval('bean' + str(eatenFlag.index(False) + 1) + 'Grid')
        else:
            results["beanEaten"] = 0
            oldGrid = None
        return results, oldGrid, realPlayerGrid1, realPlayerGrid2, performanceTrialStep, realTrialStep


class SimulationTrial():
    def __init__(self, controller, drawNewState, checkBoundary, renderOn):
        self.controller = controller
        self.drawNewState = drawNewState
        self.checkBoundary = checkBoundary
        self.renderOn = renderOn

    def __call__(self, bean1Grid, bean2Grid, playerGrid, QDict):
        initialPlayerGrid = playerGrid
        reactionTime = list()
        actionList = list()
        goalList = list()
        trajectory = [initialPlayerGrid]
        stepCount = 0
        pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT])
        results = co.OrderedDict()
        if self.renderOn:
            self.drawNewState(bean1Grid, bean2Grid, initialPlayerGrid)

        realPlayerGrid = initialPlayerGrid
        pause = True
        initialTime = time.get_ticks()
        while pause:
            playerGrid, action = self.controller(realPlayerGrid, bean1Grid, bean2Grid, QDict)
            reactionTime.append(time.get_ticks() - initialTime)
            goal = inferGoal(trajectory[-1], playerGrid, bean1Grid, bean2Grid)
            goalList.append(goal)
            eatenFlag = checkEaten(bean1Grid, bean2Grid, playerGrid)
            realPlayerGrid = self.checkBoundary(playerGrid)
            if self.renderOn:
                self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid)
                pg.time.wait(50)
            trajectory.append(list(realPlayerGrid))
            actionList.append(action)
            stepCount = stepCount + 1
            pause = checkTerminationOfTrial(action, eatenFlag)
        pg.event.set_blocked([pg.KEYDOWN, pg.KEYUP])
        results["bean1GridX"] = bean1Grid[0]
        results["bean1GridY"] = bean1Grid[1]
        results["bean2GridX"] = bean2Grid[0]
        results["bean2GridY"] = bean2Grid[1]
        results["playerGridX"] = initialPlayerGrid[0]
        results["playerGridY"] = initialPlayerGrid[1]
        results["reactionTime"] = str(reactionTime)
        results["trajectory"] = str(trajectory)
        results["aimAction"] = str(actionList)
        results["goal"] = str(goalList)
        if True in eatenFlag:
            results["beanEaten"] = eatenFlag.index(True) + 1
            oldGrid = eval('bean' + str(eatenFlag.index(False) + 1) + 'Grid')
        else:
            results["beanEaten"] = 0
            oldGrid = None
        return results, oldGrid, playerGrid


class TrialForDemo():
    def __init__(self, controller, drawNewState, checkBoundary, saveImageDir):
        self.controller = controller
        self.drawNewState = drawNewState
        self.checkBoundary = checkBoundary
        self.saveImageDir = saveImageDir

    def __call__(self, bean1Grid, bean2Grid, playerGrid):
        initialPlayerGrid = playerGrid
        reactionTime = list()
        actionList = list()
        goalList = list()
        trajectory = [initialPlayerGrid]
        stepCount = 0
        results = co.OrderedDict()

        pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT])
        screen = self.drawNewState(bean1Grid, bean2Grid, initialPlayerGrid)

        realPlayerGrid = initialPlayerGrid
        pause = True
        initialTime = time.get_ticks()
        while pause:
            playerGrid, action = self.controller(bean1Grid, bean2Grid, realPlayerGrid)
            reactionTime.append(time.get_ticks() - initialTime)
            goal = inferGoal(trajectory[-1], playerGrid, bean1Grid, bean2Grid)
            goalList.append(goal)
            eatenFlag = checkEaten(bean1Grid, bean2Grid, playerGrid)
            realPlayerGrid = self.checkBoundary(playerGrid)

            filenameList = os.listdir(self.saveImageDir)
            pg.image.save(screen, self.saveImageDir + '/' + str(len(filenameList)) + '.png')

            screen = self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid)
            trajectory.append(list(realPlayerGrid))
            actionList.append(action)
            stepCount = stepCount + 1
            pause = checkTerminationOfTrial(action, eatenFlag)
        pg.event.set_blocked([pg.KEYDOWN, pg.KEYUP])
        results["bean1GridX"] = bean1Grid[0]
        results["bean1GridY"] = bean1Grid[1]
        results["bean2GridX"] = bean2Grid[0]
        results["bean2GridY"] = bean2Grid[1]
        results["playerGridX"] = initialPlayerGrid[0]
        results["playerGridY"] = initialPlayerGrid[1]
        results["reactionTime"] = str(reactionTime)
        results["trajectory"] = str(trajectory)
        results["aimAction"] = str(actionList)
        results["goal"] = str(goalList)
        if True in eatenFlag:
            results["beanEaten"] = eatenFlag.index(True) + 1
            oldGrid = eval('bean' + str(eatenFlag.index(False) + 1) + 'Grid')
        else:
            results["beanEaten"] = 0
            oldGrid = None
        return results, oldGrid, playerGrid
