import pygame as pg
import os
import collections as co
import numpy as np
import pickle
import sys
import math
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))

from src.Visualization import DrawBackground, DrawNewStateWithRole, DrawImage
from src.Controller import HumanController, HumanController2, CheckBoundary
from src.UpdateWorld import *
from src.Trial import Trial
from src.Experiment import Experiment
from src.Writer import WriteDataFrameToCSV


def main():
    dimension = 15
    bounds = [0, 0, dimension - 1, dimension - 1]
    condition = [-5, -3, -1, 0, 1, 3, 5]
    minDistanceBetweenGrids = max(condition) + 1
    maxDistanceBetweenGrids = calculateMaxDistanceOfGrid(bounds) - minDistanceBetweenGrids
    initialWorld = InitialWorld(bounds)
    updateWorld = UpdateWorld(bounds, condition, minDistanceBetweenGrids, maxDistanceBetweenGrids)
    pg.init()
    screenWidth = 600
    screenHeight = 600
    # screen = pg.display.set_mode((screenWidth, screenHeight), pg.FULLSCREEN)
    screen = pg.display.set_mode((screenWidth, screenHeight))
    leaveEdgeSpace = 2
    lineWidth = 1
    # backgroundColor = [205, 255, 205]
    backgroundColor = [255, 255, 255]
    lineColor = [0, 0, 0]
    targetColor = [0, 153, 51]
    # playerColor = [50, 50, 255]
    playerColor = [187, 0, 0]
    player1Color = [51, 161, 201]
    player2Color = [227, 207, 87]
    targetRadius = 10
    playerRadius = 10
    playerBGRadius = 14
    textColorTuple = (255, 50, 50)
    # roleSwitchStepList = list(range(1,6)) # large -30
    roleSwitchStepList = list(range(20,30))


    pg.event.set_allowed([pg.KEYDOWN, pg.QUIT])
    picturePath = os.path.abspath(os.path.join(os.getcwd(), os.pardir)) + '/pictures/'
    resultsPath = os.path.abspath(os.path.join(os.getcwd(), os.pardir)) + '/results/'

    humanController = HumanController(dimension)
    controller1 = humanController
    humanController2 = HumanController2(dimension)
    controller2 = humanController2
    experimentValues = co.OrderedDict()
#    experimentValues["name"] = input("Please enter your name:").capitalize()

    experimentValues["pair"] = 21
    experimentValues["gender1"] = 'm'
    experimentValues["name1"] = 'chensongjue'
    experimentValues["age1"] = 23
    experimentValues["name2"] = 'chenminghui'
    experimentValues["age2"] = 24
    experimentValues["gender2"] = experimentValues["gender1"]

    experimentValues["condition"] = 'None'
    writerPath = resultsPath + 'pair_' + str(experimentValues["pair"]) + '_' + experimentValues['name1'] + experimentValues['name2'] + '.csv'
    writer = WriteDataFrameToCSV(writerPath)

    introductionImage = pg.image.load(picturePath + 'introduction.png')
    restImage = pg.image.load(picturePath + 'rest.png')
    finishImage = pg.image.load(picturePath + 'finish.png')
    introductionImage = pg.transform.scale(introductionImage, (screenWidth, screenHeight))
    finishImage = pg.transform.scale(finishImage, (int(screenWidth * 2 / 3), int(screenHeight / 4)))
    drawBackground = DrawBackground(screen, dimension, leaveEdgeSpace, backgroundColor, lineColor, lineWidth, textColorTuple)
    drawNewState = DrawNewStateWithRole(screen, drawBackground, targetColor, playerColor, player1Color, player2Color, targetRadius, playerRadius, playerBGRadius)
    drawImage = DrawImage(screen)

    block = 15
    designValues = createDesignValues(condition * 3, block)
    # block = 1
    # designValues = createDesignValues(condition, block)
    checkBoundary = CheckBoundary([0, dimension - 1], [0, dimension - 1])
    trial = Trial(controller1, controller2, drawNewState, checkBoundary, roleSwitchStepList)

    numberOfRest = 6
    restTrialInterval = math.ceil(len(designValues) / (numberOfRest + 1))
    restTrial = list(range(0, len(designValues), restTrialInterval))

    experiment = Experiment(trial, writer, experimentValues, initialWorld, updateWorld, drawImage, resultsPath, minDistanceBetweenGrids, maxDistanceBetweenGrids, restImage, finishImage, restTrial, roleSwitchStepList)
    drawImage(introductionImage)
    experiment(designValues)
    # print(len(designValues))


if __name__ == "__main__":
    main()
