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
    return np.round(angle)

def calAngle(lastDirection, playerGrid, target1Grid, target2Grid):
    vectorBetweenTarget1AndPlayer = np.array(target1Grid) - np.array(playerGrid)
    vectorBetweenTarget2AndPlayer = np.array(target2Grid) - np.array(playerGrid)
    angle1 = computeAngleBetweenTwoVectors(vectorBetweenTarget1AndPlayer,lastDirection)
    angle2 = computeAngleBetweenTwoVectors(vectorBetweenTarget2AndPlayer,lastDirection)

    return [angle1, angle2]

def requiredDirectionSwtich(angle):
    if angle > 90:
        numSwtich = 1
    else:
        numSwtich = 0
    return numSwtich

# def requiredDirectionSwtich(angle):
#     numSwtich = 0
#     if angle <= 90:
#         numSwtich = 1
#     elif angle>90 and angle <180:
#         numSwtich = 2
#     elif angle == 180:
#         numSwtich = 1
#     return numSwtich


if __name__ == '__main__':
    hasPreprocessedData = 0

    if hasPreprocessedData:
        df = pd.read_csv(os.path.join(DIRNAME, '../results/Exp3DataWithAngle.csv'))

    else:
        resultsPath = os.path.join(os.path.join(DIRNAME, '..'), 'results')

        participants = ['human', 'MEU']
        dataPaths = [os.path.join(resultsPath, participant) for participant in participants]
        dfList = [pd.concat(map(pd.read_csv, glob.glob(os.path.join(dataPath, '*.csv'))), sort=False) for dataPath in dataPaths]
        df = pd.concat(dfList, sort=True)
        df = df.rename(columns={'Unnamed: 0': 'trialIndex'})

        df['lastDirection'] = df.apply(lambda x: eval(x['aimAction'])[-1], axis=1)
        lastDirectionList = [(0,0)] + df['lastDirection'].to_list()[:-1]
        df['lastDirection'] = lastDirectionList

        df['initActionAngleToTargets'] = df.apply(lambda x: calAngle( x['lastDirection'], (x['playerGridX'],x['playerGridY']), (x['bean1GridX'], x['bean1GridY']), (x['bean2GridX'], x['bean2GridY'])), axis=1)


        df['initAngleDiffBetweenToNewAndold'] = df.apply(lambda x: x['initActionAngleToTargets'][1] - x['initActionAngleToTargets'][0], axis=1)

        df['initSwtichDiffBetweenToNewAndold'] = df.apply(lambda x: requiredDirectionSwtich(x['initActionAngleToTargets'][1]) - requiredDirectionSwtich(x['initActionAngleToTargets'][0]), axis=1)


        df['toOldAngle'] = df.apply(lambda x: x['initActionAngleToTargets'][0], axis=1)
        df['toNewAngle'] = df.apply(lambda x: x['initActionAngleToTargets'][1], axis=1)


        totalTrials = max(df["trialIndex"])
        numOfRestTrial = 6
        restTrialInterval = math.ceil(totalTrials / numOfRestTrial)
        restTrials = list(range(0, totalTrials, restTrialInterval))

        df = df[~df.trialIndex.isin(restTrials)]

        # print(df)
        # print(researchpy.ttest(df['toOldAngle'], df['toNewAngle']))
        # gg

        df.condition = df.apply(lambda x: int(x['condition']), axis=1)
        df["eatOld"] = df.apply(lambda x: isEatOld(x['beanEaten']), axis=1)

        df['participantsType'] = ['MEU' if 'max' in name else 'Humans' for name in df['name']]
        df['responseTime'] = df.apply(lambda x: np.mean(eval(x['reactionTime'])[0]), axis=1)

        # df = df[df['condition'] == 0]
        statsTable = researchpy.summary_cont(df["eatOld"])
        # print(statsTable)
        # print(researchpy.crosstab(df['name'], df['condition']))



    humanDf = df[df.participantsType == 'Humans']
    # print(researchpy.summary_cont(df['initSwtichDiffBetweenToNewAndold']))
    print(researchpy.ttest(humanDf['toOldAngle'], df['toNewAngle']))
    gg

    CItable = researchpy.summary_cont(humanDf.groupby(['condition'])['initSwtichDiffBetweenToNewAndold'])

    CItable = researchpy.crosstab(humanDf['condition'], humanDf['initSwtichDiffBetweenToNewAndold'])
    pd.set_option('display.width',None)
    print(CItable)

