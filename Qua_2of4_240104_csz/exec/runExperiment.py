import pygame as pg
import os
import collections as co
import numpy as np
import pickle
import sys
import math
import random
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))
from src.Visualization import DrawBackground, DrawNewStateQuaternary, DrawImage, DrawImageDoubleKey
from src.Controller import HumanControllerNoUpdate, CheckBoundary
from src.UpdateWorld import *
from src.Trial import TrialQuaternarySyn
from src.Experiment import ExperimentQuaternary
from src.Writer import WriteDataFrameToCSV

def main():
    dimension = 15
    bounds = [0, 0, dimension - 1, dimension - 1]
    condition = [-5, -3, -1, 0, 1, 3, 5]
    # condition = [-3, -2, -1, 0, 1, 2, 3]

    keyPressInterval = 0
    minDistanceBetweenGrids = max(condition) + 4
    maxDistanceBetweenGrids = calculateMaxDistanceOfGrid(bounds) - minDistanceBetweenGrids
    updatePlayerPosition = False
    ifFullScreen = True 
    initialWorld = InitialWorldQuaternary(bounds)
    # updateWorld = UpdateMap(dimension, minDistanceBetweenGrids)
    updateWorld = UpdateMapWithRejectSample(dimension, minDistanceBetweenGrids, condition)

    pg.init()
    screenWidth = 600
    screenHeight = 600
    screen = pg.display.set_mode((screenWidth, screenHeight),ifFullScreen)
    leaveEdgeSpace = 2
    lineWidth = 1
    backgroundColor = [190, 230, 190]
    lineColor = [0, 0, 0]   
    playerColor = [0, 0, 0]
    player2Color = [255,255,255]
    targetRadius = 10
    playerRadius = 10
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
    experimentValues["pair"] = 240104
    experimentValues["namePlayer1"] = "csz"
    experimentValues["namePlayer2"] = "test"
    experimentValues["condition"] = 'None'
    writerPath = resultsPath + 'synpair' + str(experimentValues["pair"]) + '_' + experimentValues["namePlayer1"] + '-' + experimentValues["namePlayer2"] + '.csv'
    writer = WriteDataFrameToCSV(writerPath)

    introductionImage = pg.image.load(picturePath + 'introduction.png')
    restImage = pg.image.load(picturePath + 'rest.png')
    finishImage = pg.image.load(picturePath + 'finish.png')
    introductionImage = pg.transform.scale(introductionImage, (screenWidth, screenHeight))
    finishImage = pg.transform.scale(finishImage, (int(screenWidth * 2 / 3), int(screenHeight / 4)))
    drawBackground = DrawBackground(screen, dimension, leaveEdgeSpace, backgroundColor, lineColor, lineWidth, textColorTuple)
    drawNewState = DrawNewStateQuaternary(screen, drawBackground, playerColor, player2Color, textColor, targetRadius, playerRadius)
    drawImage = DrawImage(screen)
    drawIntroImage = DrawImageDoubleKey(screen)

    block = 10
    repeatInABlock = 3

    designValues = createDesignValues(condition * repeatInABlock, block)
    checkBoundary = CheckBoundary([0, dimension - 1], [0, dimension - 1])
    trial = TrialQuaternarySyn(controller, drawNewState, checkBoundary, keyPressInterval)

    numberOfRest = 6
    restTrialInterval = math.ceil(len(designValues) / (numberOfRest + 1))
    restTrial = list(range(0, len(designValues), restTrialInterval))

    experiment = ExperimentQuaternary(trial, writer, experimentValues, initialWorld, updateWorld, drawIntroImage, resultsPath, minDistanceBetweenGrids, maxDistanceBetweenGrids, restImage, finishImage, restTrial)
    # drawIntroImage(introductionImage)
    experiment(designValues)

if __name__ == "__main__":
    main()
