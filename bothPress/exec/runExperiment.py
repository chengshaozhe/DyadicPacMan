import pygame as pg
import os
import collections as co
import numpy as np
import pickle
import sys
import math
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))

from src.Visualization import DrawBackground, DrawNewStateDyadic, DrawImage, DrawImageDoubleKey
from src.Controller import HumanControllerNoUpdate, CheckBoundary
from src.UpdateWorld import *
from src.Trial import TrialDyadicSyn
from src.Experiment import ExperimentDyadic
from src.Writer import WriteDataFrameToCSV


def main():
    dimension = 15
    bounds = [0, 0, dimension - 1, dimension - 1]
    condition = [-5, -3, -1, 0, 1, 3, 5]
   # condition = [-10, -6, -2, 0, 2, 6, 10]
    keyPressInterval = 0
    minDistanceBetweenGrids = max(condition) + 1
#    minDistanceBetweenGrids = max(condition) + 1
    maxDistanceBetweenGrids = calculateMaxDistanceOfGrid(bounds) - minDistanceBetweenGrids
    updatePlayerPosition = False
    ifFullScreen = True
    initialWorld = InitialWorldDyadic(bounds)
    updateWorld = UpdateWorldDyadic(bounds, condition, minDistanceBetweenGrids, maxDistanceBetweenGrids, updatePlayerPosition)
    pg.init()
    screenWidth = 600
    screenHeight = 600
    # screen = pg.display.set_mode((screenWidth, screenHeight), pg.FULLSCREEN)
    screen = pg.display.set_mode((screenWidth, screenHeight))

    leaveEdgeSpace = 2
    lineWidth = 1
#    backgroundColor = [205, 255, 205]
    backgroundColor = [180, 180, 180]
    lineColor = [0, 0, 0]
    targetColor = [255, 50, 50]
#    playerColor = [50, 50, 255]
#    player2Color = [0, 155, 50]
    playerColor = [0, 0, 0]
    player2Color = [255, 255, 255]
    textColor = [255, 255, 255]
    targetRadius = 10
    playerRadius = 10
    textColorTuple = (255, 50, 50)

    pg.event.set_allowed([pg.KEYDOWN, pg.QUIT])
    # Use the script's directory (not the current working directory) so that
    # the code works no matter where it is launched from.
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    picturePath = os.path.join(base_dir, 'pictures') + os.sep
    resultsPath = os.path.join(base_dir, 'results') + os.sep

    humanController = HumanControllerNoUpdate(dimension)
    controller = humanController
    experimentValues = co.OrderedDict()
#    experimentValues["pair"] = input("Please enter the pair number:").capitalize()
#    experimentValues["namePlayer1"] = input("Please enter the name of the left one in English:").capitalize()
#    experimentValues["namePlayer2"] = input("Please enter the name of the right one:").capitalize()
    experimentValues["pair"] = 9
    experimentValues["namePlayer1"] = "zhangshiyu"
    experimentValues["namePlayer2"] = "liuqian"
    experimentValues["condition"] = 'None'
    writerPath = resultsPath + 'synPair' + str(experimentValues["pair"]) + '_' + experimentValues["namePlayer1"] + '.csv'
    writer = WriteDataFrameToCSV(writerPath)

    introductionImage = pg.image.load(picturePath + 'introduction.png')
    restImage = pg.image.load(picturePath + 'rest.png')
    finishImage = pg.image.load(picturePath + 'finish.png')
    introductionImage = pg.transform.scale(introductionImage, (screenWidth, screenHeight))
    finishImage = pg.transform.scale(finishImage, (int(screenWidth * 2 / 3), int(screenHeight / 4)))
    drawBackground = DrawBackground(screen, dimension, leaveEdgeSpace, backgroundColor, lineColor, lineWidth, textColorTuple)
    # drawNewState = DrawNewState(screen, drawBackground, targetColor, playerColor, targetRadius, playerRadius)
    drawNewState = DrawNewStateDyadic(screen, drawBackground, targetColor, playerColor, player2Color, textColor, targetRadius,
                                playerRadius)

    drawImage = DrawImage(screen)
    drawIntroImage = DrawImageDoubleKey(screen)

    block = 10
    # block = 15
    repeatInABlock = 3
    designValues = createDesignValues(condition * repeatInABlock, block)
    print(len(designValues))

    checkBoundary = CheckBoundary([0, dimension - 1], [0, dimension - 1])
    trial = TrialDyadicSyn(controller, drawNewState, checkBoundary, keyPressInterval)

#    numberOfRest = 6
    numberOfRest = 4
    restTrialInterval = math.ceil(len(designValues) / (numberOfRest + 1))
    restTrial = list(range(0, len(designValues), restTrialInterval))

    experiment = ExperimentDyadic(trial, writer, experimentValues, initialWorld, updateWorld, drawIntroImage, resultsPath, minDistanceBetweenGrids, maxDistanceBetweenGrids, restImage, finishImage, restTrial)

    drawIntroImage(introductionImage)
    experiment(designValues)


if __name__ == "__main__":
    main()
