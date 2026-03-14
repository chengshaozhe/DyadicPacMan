import pygame as pg
import os
import pandas as pd
import collections as co
import numpy as np
import pickle
import sys
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))
from src.UpdateWorld import *

class Experiment():
    def __init__(self, trial, writer, experimentValues, initialWorld, updateWorld, drawImage, resultsPath, minDistanceBetweenGrids, maxDistanceBetweenGrids, restImage, finishImage, restTrial):
        self.trial = trial
        self.writer = writer
        self.experimentValues = experimentValues
        self.initialWorld = initialWorld
        self.updateWorld = updateWorld
        self.drawImage = drawImage
        self.resultsPath = resultsPath
        self.minDistanceBetweenGrids = minDistanceBetweenGrids
        self.maxDistanceBetweenGrids = maxDistanceBetweenGrids
        self.restImage = restImage
        self.finishImage = finishImage
        self.restTrial = restTrial

    def __call__(self, designValues):
        bean1Grid, bean2Grid, playerGrid, angle = self.initialWorld(self.minDistanceBetweenGrids, self.maxDistanceBetweenGrids)
        trialIndex = 0
        while trialIndex < len(designValues):
            self.experimentValues["angle"] = angle
            results, bean1Grid, playerGrid = self.trial(bean1Grid, bean2Grid, playerGrid)
            response = self.experimentValues.copy()
            response.update(results)
            responseDF = pd.DataFrame(response, index=[trialIndex])
            self.writer(responseDF)
            bean2Grid, nextCondition, angle = self.updateWorld(bean1Grid, playerGrid, designValues[trialIndex])
            self.experimentValues["angle"] = angle
            self.experimentValues["condition"] = nextCondition
            designValues = adjustDesignValues(nextCondition, trialIndex, designValues)
            trialIndex = trialIndex + 1
            if trialIndex in self.restTrial:
                self.drawImage(self.restImage)
        self.drawImage(self.finishImage)

class ExperimentDyadic():
    def __init__(self, trial, writer, experimentValues, initialWorld, updateWorld, drawImage, resultsPath,
                 minDistanceBetweenGrids, maxDistanceBetweenGrids, restImage, finishImage, restTrial):
        self.trial = trial
        self.writer = writer
        self.experimentValues = experimentValues
        self.initialWorld = initialWorld
        self.updateWorld = updateWorld
        self.drawImage = drawImage
        self.resultsPath = resultsPath
        self.minDistanceBetweenGrids = minDistanceBetweenGrids
        self.maxDistanceBetweenGrids = maxDistanceBetweenGrids
        self.restImage = restImage
        self.finishImage = finishImage
        self.restTrial = restTrial

    def __call__(self, designValues):
        bean1Grid, bean2Grid, playerGrid, player2Grid, angle1, angle2 = self.initialWorld(self.minDistanceBetweenGrids, self.maxDistanceBetweenGrids)
        trialIndex = 0
        performanceTrialStepList = list()
        realTrialStepList = list()
        while trialIndex < len(designValues):
            self.experimentValues["angle1"] = angle1
            self.experimentValues["angle2"] = angle2
            results, bean1Grid, playerGrid, player2Grid, performanceTrialStep, realTrialStep = self.trial(bean1Grid, bean2Grid,playerGrid, player2Grid)
            response = self.experimentValues.copy()
            response.update(results)
            responseDF = pd.DataFrame(response, index=[trialIndex])
            self.writer(responseDF)
            bean2Grid, nextCondition, angle1, angle2, playerGrid, player2Grid = self.updateWorld(bean1Grid, playerGrid, player2Grid, designValues[trialIndex])
            self.experimentValues["angle1"] = angle1
            self.experimentValues["angle2"] = angle2
            self.experimentValues["condition"] = nextCondition
            designValues = adjustDesignValues(nextCondition, trialIndex, designValues)
            trialIndex = trialIndex + 1
            performanceTrialStepList.append(performanceTrialStep)
            realTrialStepList.append(realTrialStep)
            if trialIndex in self.restTrial:
                self.drawImage(self.restImage)
        #        print("performance: " + str(np.mean(performanceTrialStepList)) + ", leastStep:" + str(np.mean(realTrialStepList)))
        print("rate: " + str(
            1 - (np.mean(performanceTrialStepList) - np.mean(realTrialStepList)) / np.mean(realTrialStepList)))
        self.drawImage(self.finishImage)


class ExperimentQuaternary():
    def __init__(self, trial, writer, experimentValues, initialWorld, updateWorld, drawImage, resultsPath, minDistanceBetweenGrids, maxDistanceBetweenGrids, restImage, finishImage, restTrial):
        self.trial = trial
        self.writer = writer
        self.experimentValues = experimentValues
        self.initialWorld = initialWorld
        self.updateWorld = updateWorld
        self.drawImage = drawImage
        self.resultsPath = resultsPath
        self.minDistanceBetweenGrids = minDistanceBetweenGrids
        self.maxDistanceBetweenGrids = maxDistanceBetweenGrids
        self.restImage = restImage
        self.finishImage = finishImage
        self.restTrial = restTrial

    def __call__(self, designValues):
        bean11Grid, bean12Grid, bean21Grid, bean22Grid, player1Grid, player2Grid = self.initialWorld(self.minDistanceBetweenGrids, self.maxDistanceBetweenGrids)
        #print(bean11Grid, bean12Grid, bean21Grid, bean22Grid, player1Grid, player2Grid )
        trialIndex = 0
        performanceTrialStepList = list()
        realTrialStepList = list()
        while trialIndex < len(designValues):
            results, bean11Grid, bean12Grid, player1Grid, player2Grid, performanceTrialStep, realTrialStep = self.trial(bean11Grid, bean12Grid, bean21Grid, bean22Grid, player1Grid, player2Grid)
            #bean11 bean12代表未被吃掉的豆子
            response = self.experimentValues.copy()
            response.update(results)
            # print(response)
            responseDF = pd.DataFrame(response, index=[trialIndex])
            self.writer(responseDF)
            bean21Grid, bean22Grid, nextCondition, player1Grid, player2Grid = self.updateWorld(bean11Grid, bean12Grid, player1Grid, player2Grid, designValues[trialIndex])
            self.experimentValues["condition"] = nextCondition
            designValues = adjustDesignValues(nextCondition, trialIndex, designValues)
            trialIndex = trialIndex + 1
            performanceTrialStepList.append(performanceTrialStep)
            realTrialStepList.append(realTrialStep)
            if trialIndex in self.restTrial:
                self.drawImage(self.restImage)
#        print("performance: " + str(np.mean(performanceTrialStepList)) + ", leastStep:" + str(np.mean(realTrialStepList)))
        print("rate: " + str(1-(np.mean(performanceTrialStepList)-np.mean(realTrialStepList))/np.mean(realTrialStepList)))
        self.drawImage(self.finishImage)


class ModelExperiment():
    def __init__(self, trial, writer, experimentValues, initialWorld, updateWorld, drawImage, resultsPath, minDistanceBetweenGrids, maxDistanceBetweenGrids):
        self.trial = trial
        self.writer = writer
        self.experimentValues = experimentValues
        self.initialWorld = initialWorld
        self.updateWorld = updateWorld
        self.drawImage = drawImage
        self.resultsPath = resultsPath
        self.minDistanceBetweenGrids = minDistanceBetweenGrids
        self.maxDistanceBetweenGrids = maxDistanceBetweenGrids

    def __call__(self, designValues):
        bean1Grid, bean2Grid, playerGrid, angle = self.initialWorld(self.minDistanceBetweenGrids, self.maxDistanceBetweenGrids)
        trialIndex = 0
        while trialIndex < len(designValues):
            self.experimentValues["angle"] = angle
            results, bean1Grid, playerGrid = self.trial(bean1Grid, bean2Grid, playerGrid)
            response = self.experimentValues.copy()
            response.update(results)
            responseDF = pd.DataFrame(response, index=[trialIndex])
            self.writer(responseDF)
            bean2Grid, nextCondition, angle = self.updateWorld(bean1Grid, playerGrid, designValues[trialIndex])
            self.experimentValues["angle"] = angle
            self.experimentValues["condition"] = nextCondition
            
            designValues = adjustDesignValues(nextCondition, trialIndex, designValues)
            trialIndex = trialIndex + 1


class ModelSimulation():
    def __init__(self, trial, writer, experimentValues, initialWorld, updateWorld, drawImage, resultsPath, minDistanceBetweenGrids, maxDistanceBetweenGrids, runVI):
        self.trial = trial
        self.writer = writer
        self.experimentValues = experimentValues
        self.initialWorld = initialWorld
        self.updateWorld = updateWorld
        self.drawImage = drawImage
        self.resultsPath = resultsPath
        self.minDistanceBetweenGrids = minDistanceBetweenGrids
        self.maxDistanceBetweenGrids = maxDistanceBetweenGrids
        self.runVI = runVI

    def __call__(self, designValues):
        bean1Grid, bean2Grid, playerGrid, angle = self.initialWorld(self.minDistanceBetweenGrids, self.maxDistanceBetweenGrids)
        trialIndex = 0
        while trialIndex < len(designValues):
            self.experimentValues["angle"] = angle
            QDict = self.runVI((bean1Grid, bean2Grid))
            results, bean1Grid, playerGrid = self.trial(bean1Grid, bean2Grid, playerGrid, QDict)
            response = self.experimentValues.copy()
            response.update(results)
            responseDF = pd.DataFrame(response, index=[trialIndex])
            self.writer(responseDF)
            bean2Grid, nextCondition, angle = self.updateWorld(bean1Grid, playerGrid, designValues[trialIndex])
            self.experimentValues["angle"] = angle
            self.experimentValues["condition"] = nextCondition
            designValues = adjustDesignValues(nextCondition, trialIndex, designValues)
            trialIndex = trialIndex + 1
