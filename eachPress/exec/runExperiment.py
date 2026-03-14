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
from src.Trial import TrialDyadic
from src.Experiment import ExperimentDyadic
from src.Writer import WriteDataFrameToCSV


def main():
    dimension = 15
    bounds = [0, 0, dimension - 1, dimension - 1]
#    condition = [-5, -3, -1, 0, 1, 3, 5]
    condition = [-10, -6, -2, 0, 2, 6, 10]
    keyPressInterval = 150
    minDistanceBetweenGrids = 1/2 * max(condition) + 1
#    minDistanceBetweenGrids = max(condition) + 1
    maxDistanceBetweenGrids = calculateMaxDistanceOfGrid(bounds) - minDistanceBetweenGrids
    updatePlayerPosition = False
    initialWorld = InitialWorldDyadic(bounds)
    updateWorld = UpdateWorldDyadic(bounds, condition, minDistanceBetweenGrids, maxDistanceBetweenGrids, updatePlayerPosition)
    pg.init()
    screenWidth = 800
    screenHeight = 800

    ifFullScreen = 0
    if ifFullScreen:
        screen = pg.display.set_mode((screenWidth, screenHeight), pg.FULLSCREEN)
    else:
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
    picturePath = os.path.abspath(os.path.join(os.getcwd(), os.pardir)) + '/pictures/'
    resultsPath = os.path.abspath(os.path.join(os.getcwd(), os.pardir)) + '/results/'

    humanController = HumanControllerNoUpdate(dimension)
    controller = humanController
    experimentValues = co.OrderedDict()
#    experimentValues["pair"] = input("Please enter the pair number:").capitalize()
#    experimentValues["namePlayer1"] = input("Please enter the name of the left one in English:").capitalize()
#    experimentValues["namePlayer2"] = input("Please enter the name of the right one:").capitalize()
    experimentValues["pair"] = 4
    experimentValues["namePlayer1"] = "liguanhua"
    experimentValues["namePlayer2"] = "kuangjunyi"
    experimentValues["condition"] = 'None'
    writerPath = resultsPath + 'pair' + str(experimentValues["pair"]) + '_' + experimentValues["namePlayer1"] + '.csv'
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
    checkBoundary = CheckBoundary([0, dimension - 1], [0, dimension - 1])
    trial = TrialDyadic(controller, drawNewState, checkBoundary, keyPressInterval)

#    numberOfRest = 6
    numberOfRest = 4
    restTrialInterval = math.ceil(len(designValues) / (numberOfRest + 1))
    restTrial = list(range(0, len(designValues), restTrialInterval))

    experiment = ExperimentDyadic(trial, writer, experimentValues, initialWorld, updateWorld, drawIntroImage, resultsPath, minDistanceBetweenGrids, maxDistanceBetweenGrids, restImage, finishImage, restTrial)
    drawIntroImage(introductionImage)
    experiment(designValues)
    # print(len(designValues))


if __name__ == "__main__":
    main()
