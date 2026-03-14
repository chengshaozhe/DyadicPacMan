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
    elif trialIndex >=  restTrialsIndex[5]:
        blockNumber = 6
    return blockNumber

def reIndexBlock(blockIndex):
    if blockIndex <=2:
        return 1
    elif blockIndex> 2 and blockIndex <=5:
        return 2
    else :
        return 3
    return


if __name__ == '__main__':
    df = pd.read_csv(os.path.join(DIRNAME, '../results/Exp3DataTest.csv'))
    # print(df.blockIndex.value_counts())
    # zz

    df['blockIndex'] = df.apply(lambda x: reIndexBlock(x['blockIndex']), axis=1)

    df = df[df.participantsType == 'Humans']
    df = df[df['condition'] == 0]

    equalDF = pd.DataFrame()
    equalDF['eatOldRatio'] = df.groupby(['name', 'blockIndex'])["eatOld"].mean()
    equalDF['conditionType'] = 'Equal Distance'
    equalDF = equalDF.reset_index()

    equalDF['eatOldRatio'] = equalDF.apply(lambda x: np.array(x["eatOldRatio"]) * 100, axis=1)

    import pingouin as pg
    aov = pg.anova(dv='eatOldRatio', between='blockIndex', data=equalDF, detailed=True)
    aov.round(3)
    pg.print_table(aov)
    zz

# plotting
    sns.set_theme(style="white")
    plt.rcParams['figure.dpi'] = 200

    ax = sns.barplot(x="blockIndex", y="eatOldRatio", data=equalDF, ci=95, errwidth=1, capsize=.1, palette='Reds')
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')

    plt.axhline(y=50, color='k', linestyle='--', alpha=0.5)

    plt.ylim((0,100))
    # plt.xticks(fontsize=14, color='black')
    plt.yticks(fontsize=12, color='black')

    plt.xlabel('Block', fontsize=16, color='black')
    plt.ylabel('% Choose the old destination', fontsize=16, color='black')
    # plt.title('Humans vs RL', fontsize=16, color='black')
    plt.legend(loc='best')
    plt.rcParams['svg.fonttype'] = 'none'
    # plt.savefig('/Users/chengshaozhe/Downloads/exp3a.svg', dpi=600, format='svg')

    plt.show()
