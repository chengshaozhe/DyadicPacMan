import pandas as pd
import os
import glob
DIRNAME = os.path.dirname(__file__)
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import researchpy
import pickle
from scipy.interpolate import interp1d
import sys
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))
from src.dataAnalysis import *
import math

def isEatOld(beanEaten):
    if beanEaten == 1:
        return True
    else:
        return False
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 5000)

def calReactionTime(timeList, chosenStep):
    reactionTimeList = [timeList[0]] + [timeList[i + 1] - timeList[i] for i in range(len(timeList) - 1)]
    return reactionTimeList[:chosenStep]

# def calReactionTime(timeList, chosenStep):
#     timeList = timeList[::2]
#     reactionTimeList = [timeList[0]] + [timeList[i + 1] - timeList[i] for i in range(len(timeList) - 1)]
#     return reactionTimeList[:chosenStep]

if __name__ == '__main__':
    df = pd.read_csv(os.path.join(DIRNAME, '../results/Exp3DataOriginal.csv'))
    # df = pd.read_csv(os.path.join(DIRNAME, '../results/Exp3Datatest.csv'))

    df = df[df.participantsType == 'Humans']

    # df = df[df.participantsType == 'MEU']
    # df = df[df.condition == 0]

    chosenStep = 12
    df['stepReactionTime'] = df.apply(lambda x: calReactionTime(eval(x['reactionTime']),chosenStep), axis=1)

    df['stepLen'] = df.apply(lambda x: len(x['stepReactionTime']), axis=1)
    # df['stepLen'] = df.apply(lambda x: len(eval(x['reactionTime'])), axis=1)
    print(df['stepLen'].unique())

    df = df[df['stepLen'] > 4]
    xnew = np.array(list(range(chosenStep + 1)))

# plotting
    df = df.loc[:, ["stepReactionTime",'participantsType' ]]
    subjectTypes = df['participantsType'].unique()
    dfLists = [df.loc[df.participantsType == subjectType] for subjectType in subjectTypes]
    plotDf = pd.concat([pd.concat([pd.DataFrame(list(zip(xnew, row['stepReactionTime'], [subjectType] * len(xnew))), columns=['timeStep', 'stepReactionTime','participantsType']) for i, row in df.iterrows()]) for df, subjectType in zip(dfLists, subjectTypes)])

    colorList = [(0.8392156862745098, 0.15294117647058825, 0.1568627450980392),  # red
                 (0.12156862745098039, 0.4666666666666667, 0.7058823529411765)]
    ax = sns.lineplot('timeStep', 'stepReactionTime',  data=plotDf, err_style="band", ci=95, palette=colorList, alpha=0.3)


    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')

    plt.legend(loc='best', fontsize=12)
    plt.xlabel("Agent's steps over time", fontsize=14, color='black')
    plt.ylabel('RT', fontsize=14, color='black')
    # plt.ylim((0.47, 1))

    plt.xticks(fontsize=12, color='black')
    plt.yticks(fontsize=12, color='black')
    plt.rcParams['svg.fonttype'] = 'none'
    # plt.title('Inferred Goal Through Time', fontsize=fontSize, color='black')
    # plt.savefig('/Users/chengshaozhe/Downloads/exp2bStep{}.svg'.format(str(decisionStep)), dpi=600, format='svg')
    plt.show()
