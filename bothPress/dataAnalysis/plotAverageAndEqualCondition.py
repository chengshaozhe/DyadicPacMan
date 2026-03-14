import pandas as pd
import os
import glob
DIRNAME = os.path.dirname(__file__)
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

import sys
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))
from dataAnalysis import *

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 5000)


def isEatOld(beanEaten):
    if beanEaten == 1:
        return True
    else:
        return False


def cleanDataFrame(rawDataFrame):
    cleanConditionDataFrame = rawDataFrame[rawDataFrame.condition != "None"]
    cleanBeanEatenDataFrame = cleanConditionDataFrame[cleanConditionDataFrame.beanEaten != 0]
    return cleanBeanEatenDataFrame


def judgeStraightCondition(player, target1, target2):
    if player[0] == target1[0] or player[0] == target2[0] or player[1] == target1[1] or player[1] == target2[1]:
        straightCondition = True
    else:
        straightCondition = False
    return straightCondition


if __name__ == '__main__':
    df = pd.read_csv(os.path.join(DIRNAME, '../results/Exp3Data.csv'))
    print(df.participantsType.unique)

    df = df[df.participantsType=='Humans']
    dfEqual = df[df['condition'] == 0]
    equalDF = pd.DataFrame()
    equalDF['eatOldRatio'] = dfEqual.groupby(['name', 'participantsType', 'condition'])["eatOld"].mean()
    equalDF['conditionType'] = 'Equal Distance'
    equalDF = equalDF.reset_index()

    statDF = pd.DataFrame()
    statDF['eatOldRatio'] = df.groupby(['name', 'participantsType'])["eatOld"].mean()
    statDF['conditionType'] = 'All Distances Averaged'
    statDF = statDF.reset_index()

    newDf = pd.concat([statDF, equalDF])
    newDf['eatOldRatio'] = newDf.apply(lambda x: np.array(x["eatOldRatio"]) * 100, axis=1)


# plotting
    sns.set_theme(style="white")
    plt.rcParams['figure.dpi'] = 200

    colorList = [(0.8392156862745098, 0.15294117647058825, 0.1568627450980392),  # red
                 (0.12156862745098039, 0.4666666666666667, 0.7058823529411765)]
    ax = sns.barplot(x="conditionType", y="eatOldRatio", hue="participantsType", data=newDf, ci=95, errwidth=1, capsize=.1, palette=colorList)
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')

    plt.axhline(y=50, color='k', linestyle='--', alpha=0.5)

    plt.ylim((0, 70))
    # plt.xticks(fontsize=14, color='black')
    plt.yticks(fontsize=12, color='black')

    plt.xlabel('', fontsize=16, color='black')
    plt.ylabel('% Reaching the goal-old', fontsize=16, color='black')
    # plt.title('Humans vs RL', fontsize=16, color='black')
    plt.legend(loc='best')
    plt.rcParams['svg.fonttype'] = 'none'
    # plt.savefig('/Users/chengshaozhe/Downloads/exp3a.svg', dpi=600, format='svg')

    plt.show()
