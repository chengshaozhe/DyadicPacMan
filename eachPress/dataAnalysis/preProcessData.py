import pandas as pd
import os
import glob
DIRNAME = os.path.dirname(__file__)
import matplotlib.pyplot as plt
plt.style.use('ggplot')
import numpy as np
from scipy.stats import ttest_ind
import seaborn as sns
import math
import researchpy

import sys
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))
from src.dataAnalysis import *


def isEatOld(beanEaten):
    if beanEaten == 1:
        return True
    else:
        return False

def defineBlock(trialIndex, restTrialsIndex):
    blockNumber = 0
    if trialIndex >=  restTrialsIndex[0] and trialIndex < restTrialsIndex[1]:
        blockNumber = 1
    elif trialIndex >=  restTrialsIndex[1] and trialIndex < restTrialsIndex[2]:
        blockNumber = 2
    elif trialIndex >=  restTrialsIndex[2] and trialIndex < restTrialsIndex[3]:
        blockNumber = 3
    elif trialIndex >=  restTrialsIndex[3] and trialIndex < restTrialsIndex[4]:
        blockNumber = 4
    elif trialIndex >=  restTrialsIndex[4] and trialIndex < restTrialsIndex[5]:
        blockNumber = 5
    elif trialIndex >=  restTrialsIndex[5] and trialIndex < restTrialsIndex[6]:
        blockNumber = 6
    elif trialIndex >=  restTrialsIndex[6]:
        blockNumber = 7
    return blockNumber

if __name__ == '__main__':
    resultsPath = os.path.join(os.path.join(DIRNAME, '..'), 'results')

    participants = ['human', 'MEU']
    dataPaths = [os.path.join(resultsPath, participant) for participant in participants]
    dfList = [pd.concat(map(pd.read_csv, glob.glob(os.path.join(dataPath, '*.csv'))), sort=False) for dataPath in dataPaths]
    df = pd.concat(dfList, sort=True)
    df = df.rename(columns={'Unnamed: 0': 'trialIndex'})

    df['participantsType'] = ['MEU' if 'max' in name else 'Humans' for name in df['name']]
    df['responseTime'] = df.apply(lambda x: np.mean(eval(x['reactionTime'])[0]), axis=1)

    totalTrials = max(df["trialIndex"]) + 1
    numOfRestTrial = 6
    restTrialInterval = math.ceil(totalTrials / (numOfRestTrial+1))
    restTrials = list(range(0, totalTrials, restTrialInterval)) # [0, 45, 90, 135, 180, 225, 270]

    df['blockIndex'] = df.apply(lambda x: defineBlock(x['trialIndex'], restTrials),  axis=1)
    df = df[~df.trialIndex.isin(restTrials)]

    # print(df)
    print(researchpy.crosstab(df['blockIndex'], df['condition']))

    df.condition = df.apply(lambda x: int(x['condition']), axis=1)
    df["eatOld"] = df.apply(lambda x: isEatOld(x['beanEaten']), axis=1)


    # df = df[df['condition'] == 0]
    # statsTable = researchpy.summary_cont(df["eatOld"])
    # print(statsTable)
    # print(researchpy.crosstab(df['name'], df['condition']))
    # gg

    # print(researchpy.crosstab(combineDF['name'], combineDF['condition']))

    # useColNameList = ['trialIndex', 'aimAction', 'bean1GridX', 'bean1GridY',
    #                   'bean2GridX', 'bean2GridY', 'beanEaten', 'condition', 'goal', 'name',
    #                   'playerGridX', 'playerGridY', 'trajectory', 'eatOld',
    #                   'participantsType', 'responseTime']
    # df = df.loc[:, useColNameList]

    df.to_csv("../results/Exp3DataTest.csv")
