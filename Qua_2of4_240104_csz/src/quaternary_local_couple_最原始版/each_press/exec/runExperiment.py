import pygame as pg
import os
import collections as co
import numpy as np
import pickle
import sys
import math
import random
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))
#来将一个特定目录添加到Python模块搜索路径 (sys.path) 中的
#os.path.dirname(__file__)：这部分获取当前脚本的目录路径
#os.path.join(os.path.dirname(__file__), '..')：这部分将上述目录路径与另一个目录名 ".."（表示上一级目录）连接起来，以获取上一级目录的完整路径
#sys.path.append()：最后，sys.path.append() 用于将上一级目录的路径添加到Python模块搜索路径中
from src.Visualization import DrawBackground, DrawNewStateQuaternary, DrawImage, DrawImageDoubleKey
from src.Controller import HumanControllerNoUpdate, CheckBoundary
from src.UpdateWorld import *
from src.Trial import TrialQuaternary
from src.Experiment import ExperimentQuaternary
from src.Writer import WriteDataFrameToCSV


def main():
    dimension = 15
    bounds = [0, 0, dimension - 1, dimension - 1]
    condition = [-5, -3, -1, 0, 1, 3, 5]
    keyPressInterval = 0
    minDistanceBetweenGrids = max(condition) + 1  #initialworld中call，注意要不要修改
#    minDistanceBetweenGrids = max(condition) + 1
    maxDistanceBetweenGrids = calculateMaxDistanceOfGrid(bounds) - minDistanceBetweenGrids
    updatePlayerPosition = False
    ifFullScreen = False 
    initialWorld = InitialWorldQuaternary(bounds)
    updateOnebean =UpdateWorld(bounds, condition, minDistanceBetweenGrids, maxDistanceBetweenGrids)
    updateWorld = UpdateWorldQua(bounds, condition, minDistanceBetweenGrids, maxDistanceBetweenGrids,updateOnebean)

    pg.init()
    screenWidth = 600
    screenHeight = 600
    screen = pg.display.set_mode((screenWidth, screenHeight),ifFullScreen)
    gridSize = 15  #表示设置网格格数为15x15
    leaveEdgeSpace = 2
    lineWidth = 1
    #backgroundColor = [205, 255, 205]
    #backgroundColor = [175, 210, 160]
    backgroundColor = [190, 230, 190]
    lineColor = [0, 0, 0]
    
    '''
      colors = [(255, 0, 0), (200, 0, 235), (0, 0, 255), (110,20,230), (20,230,60)]
    # 在每个试验中随机选择不同的颜色
    def choose_colors(previous_colors):
        # 从颜色池中随机选择颜色
        Color1 = random.choice(colors)
        Color2 = random.choice(colors)
        # 检查选择的颜色是否与上一个试验不同
        while (Color1, Color2) == previous_colors:
            Color1 = random.choice(colors)
            Color2 = random.choice(colors)
        return Color1, Color2
    previous_colors = (None, None)  # 初始值，可以是任意值
    targetColor1, targetColor2 = choose_colors(previous_colors)
    '''
    
    #playerColor = [0, 0, 255]
    #player2Color = [40,165,50]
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
    experimentValues["pair"] = 10
    experimentValues["namePlayer1"] = "hsy"
    experimentValues["namePlayer2"] = "zjy"
    experimentValues["condition"] = 'None'
    writerPath = resultsPath + 'pair' + str(experimentValues["pair"]) + '_' + experimentValues["namePlayer1"] + '.csv'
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
    trial = TrialQuaternary(controller, drawNewState, checkBoundary, keyPressInterval)
#说明有几个block

#   numberOfRest = 6
    numberOfRest = 4
    restTrialInterval = math.ceil(len(designValues) / (numberOfRest + 1))
    restTrial = list(range(0, len(designValues), restTrialInterval))

    experiment = ExperimentQuaternary(trial, writer, experimentValues, initialWorld, updateWorld, drawIntroImage, resultsPath, minDistanceBetweenGrids, maxDistanceBetweenGrids, restImage, finishImage, restTrial)
    drawIntroImage(introductionImage)
    experiment(designValues)
#说明有几个rest

if __name__ == "__main__":
    main()
