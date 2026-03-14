import numpy as np
import pygame as pg
from pygame import time
import collections as co
import pickle
import os
import random


def calculateGridDis(grid1, grid2):
    gridDis = np.linalg.norm(np.array(grid1) - np.array(grid2), ord=1)
    return gridDis

def calculateBestTargets(target1, target2, playerGrid):
    dis1 = calculateGridDis(target1, playerGrid)
    dis2 = calculateGridDis(target2, playerGrid)
    if dis1 > dis2:
        return 2, dis2
    elif dis1 < dis2:
        return 1, dis1
    else:
        return 0, dis1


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


def checkEaten(bean1Grid, bean2Grid, humanGrid):
    if np.linalg.norm(np.array(humanGrid) - np.array(bean1Grid), ord=1) == 0:
        eatenFlag = [True, False]
    elif np.linalg.norm(np.array(humanGrid) - np.array(bean2Grid), ord=1) == 0:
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


def roleSwitch(currentRole):
    if currentRole == 1:
        return 2
    else:
        return 1
#
# class Trial():
#     def __init__(self, controller, controller2, drawNewState, checkBoundary, roleSwitchStepList):
#         self.controller = controller
#         self.controller2 = controller2
#         self.drawNewState = drawNewState
#         self.checkBoundary = checkBoundary
#         self.definedRoleSwitchStepList = roleSwitchStepList
#
#     def __call__(self, bean1Grid, bean2Grid, playerGrid, currentRole, roleSwitchIndex, roleSwitchStepCount, switchStep, realRoleSwitchStepList):
#
#         initialPlayerGrid = playerGrid
#         reactionTime = list()
#         actionList = list()
#         goalList = list()
#         stepRoleList = list()
#         ifStepSwitch = list()
#         ifTrialContainsSwitch = False
#         mainRole = currentRole
#         trajectory = [initialPlayerGrid]
#         stepCount = 0
#         results = co.OrderedDict()
#         pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT])
#         self.drawNewState(bean1Grid, bean2Grid, initialPlayerGrid, currentRole)
#         bestBean,leastStep = calculateBestTargets(bean1Grid, bean2Grid, initialPlayerGrid)
#         realPlayerGrid = initialPlayerGrid
#         pause = True
#         initialTime = time.get_ticks()
#         while pause:
#             # if roleSwitchStepCount == self.roleSwitchStepList[roleSwitchIndex]:
#             if roleSwitchStepCount == switchStep:
#                 switchStep = random.choice(self.definedRoleSwitchStepList)
#                 realRoleSwitchStepList.append(switchStep)
#                 roleSwitchIndex = roleSwitchIndex + 1
#                 roleSwitchStepCount = 0
#                 currentRole = roleSwitch(currentRole)
#                 self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid, currentRole)
#                 ifStepSwitch.append(True)
#                 mainRole = 0
#                 ifTrialContainsSwitch = True
#             else:
#
#                 ifStepSwitch.append(False)
#             print(currentRole)
#
#             if currentRole == 1:
#                 playerGrid, action = self.controller(bean1Grid, bean2Grid, realPlayerGrid)
#             else:
#                 playerGrid, action = self.controller2(bean1Grid, bean2Grid, realPlayerGrid)
#
#
#             reactionTime.append(time.get_ticks() - initialTime)
#             stepCount = stepCount + 1
#             roleSwitchStepCount = roleSwitchStepCount + 1
#             goal = inferGoal(trajectory[-1], playerGrid, bean1Grid, bean2Grid)
#             eatenFlag = checkEaten(bean1Grid, bean2Grid, playerGrid)
#             realPlayerGrid = self.checkBoundary(playerGrid)
#             self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid, currentRole)
#
#             goalList.append(goal)
#             stepRoleList.append(currentRole)
#             trajectory.append(list(realPlayerGrid))
#             actionList.append(action)
#             pause = checkTerminationOfTrial(action, eatenFlag)
#         pg.event.set_blocked([pg.KEYDOWN, pg.KEYUP])
#         results["bean1GridX"] = bean1Grid[0]
#         results["bean1GridY"] = bean1Grid[1]
#         results["bean2GridX"] = bean2Grid[0]
#         results["bean2GridY"] = bean2Grid[1]
#         results["playerGridX"] = initialPlayerGrid[0]
#         results["playerGridY"] = initialPlayerGrid[1]
#         results["reactionTime"] = str(reactionTime)
#         results["trajectory"] = str(trajectory)
#         results["aimAction"] = str(actionList)
#         results["goal"] = str(goalList)
#         results["stepRoleList"] = str(stepRoleList)
#         results["ifStepSwitch"] = str(ifStepSwitch)
#         results["ifTrialContainsSwitch"] = ifTrialContainsSwitch
#         results["mainRole"] = str(mainRole)
#         results["realRoleSwitchStepList"] = str(realRoleSwitchStepList)
#         results["bestBean"] = bestBean
#         results["leastStep"] = leastStep
#         efficiency = 1 - (len(actionList) - leastStep)/leastStep
#         results["stepError"] = efficiency
#         if True in eatenFlag:
#             results["beanEaten"] = eatenFlag.index(True) + 1
#             oldGrid = eval('bean' + str(eatenFlag.index(False) + 1) + 'Grid')
#         else:
#             results["beanEaten"] = 0
#             oldGrid = None
#         return results, oldGrid, playerGrid, currentRole, roleSwitchIndex, roleSwitchStepCount, switchStep, realRoleSwitchStepList, efficiency

##  role switch by eating a bean
class Trial():
    def __init__(self, controller, controller2, drawNewState, checkBoundary, roleSwitchStepList):
        self.controller = controller
        self.controller2 = controller2
        self.drawNewState = drawNewState
        self.checkBoundary = checkBoundary
        self.definedRoleSwitchStepList = roleSwitchStepList

    def __call__(self, bean1Grid, bean2Grid, playerGrid, currentRole, roleSwitchIndex, roleSwitchStepCount, switchStep, realRoleSwitchStepList):

        initialPlayerGrid = playerGrid
        reactionTime = list()
        actionList = list()
        goalList = list()
        stepRoleList = list()
        ifStepSwitch = list()
        ifTrialContainsSwitch = False
        mainRole = currentRole
        trajectory = [initialPlayerGrid]
        stepCount = 0
        results = co.OrderedDict()
        pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT])
        self.drawNewState(bean1Grid, bean2Grid, initialPlayerGrid, currentRole)
        bestBean,leastStep = calculateBestTargets(bean1Grid, bean2Grid, initialPlayerGrid)
        realPlayerGrid = initialPlayerGrid
        pause = True
        initialTime = time.get_ticks()
        while pause:
            # if roleSwitchStepCount == switchStep:
            #     switchStep = random.choice(self.definedRoleSwitchStepList)
            #     realRoleSwitchStepList.append(switchStep)
            #     roleSwitchIndex = roleSwitchIndex + 1
            #     roleSwitchStepCount = 0
            #     currentRole = roleSwitch(currentRole)
            #     self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid, currentRole)
            #     ifStepSwitch.append(True)
            #     mainRole = 0
            #     ifTrialContainsSwitch = True
            # else:
            #
            #     ifStepSwitch.append(False)
            # print(currentRole)

            if roleSwitchStepCount == switchStep:
                switchStep = random.choice(self.definedRoleSwitchStepList)
                realRoleSwitchStepList.append(switchStep)
                roleSwitchIndex = roleSwitchIndex + 1
                roleSwitchStepCount = 0
                # currentRole = roleSwitch(currentRole)
                # self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid, currentRole)
                ifStepSwitch.append(True)
                # mainRole = 0
                ifTrialContainsSwitch = True
            else:
                ifStepSwitch.append(False)

            if currentRole == 1:
                playerGrid, action = self.controller(bean1Grid, bean2Grid, realPlayerGrid)
            else:
                playerGrid, action = self.controller2(bean1Grid, bean2Grid, realPlayerGrid)


            reactionTime.append(time.get_ticks() - initialTime)
            stepCount = stepCount + 1
            roleSwitchStepCount = roleSwitchStepCount + 1
            goal = inferGoal(trajectory[-1], playerGrid, bean1Grid, bean2Grid)
            eatenFlag = checkEaten(bean1Grid, bean2Grid, playerGrid)
            realPlayerGrid = self.checkBoundary(playerGrid)
            self.drawNewState(bean1Grid, bean2Grid, realPlayerGrid, currentRole)

            goalList.append(goal)
            stepRoleList.append(currentRole)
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
        results["stepRoleList"] = str(stepRoleList)
        results["ifStepSwitch"] = str(ifStepSwitch)
        results["ifTrialContainsSwitch"] = ifTrialContainsSwitch
        results["mainRole"] = str(mainRole)
        results["realRoleSwitchStepList"] = str(realRoleSwitchStepList)
        results["bestBean"] = bestBean
        results["leastStep"] = leastStep
        efficiency = 1 - (len(actionList) - leastStep)/leastStep
        trialTime = reactionTime[-1]
        results["stepError"] = efficiency
        if True in eatenFlag:
            results["beanEaten"] = eatenFlag.index(True) + 1
            oldGrid = eval('bean' + str(eatenFlag.index(False) + 1) + 'Grid')
            currentRole = roleSwitch(currentRole)
        else:
            results["beanEaten"] = 0
            oldGrid = None
        return results, oldGrid, playerGrid, currentRole, roleSwitchIndex, roleSwitchStepCount, switchStep, realRoleSwitchStepList, efficiency, trialTime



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
