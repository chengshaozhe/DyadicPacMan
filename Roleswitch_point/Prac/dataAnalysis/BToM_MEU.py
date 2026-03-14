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

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 5000)

def calPosteriorByChosenSteps(goalPosteriorList, xnew):
    if len(goalPosteriorList) >= len(xnew):
        goalPosterior = np.array(goalPosteriorList)[xnew]
    else:
        goalPosteriorList = goalPosteriorList + [np.nan]* (len(xnew) - len(goalPosteriorList))
        goalPosterior = np.array(goalPosteriorList)
    return goalPosterior


if __name__ == '__main__':
    df = pd.read_csv(os.path.join(DIRNAME, '../results/Exp3Data.csv'))
    # df = pd.read_csv(os.path.join(DIRNAME, '../results/reward_30noise0_softmaxBeta2.5/softmaxBeta2.5_0.csv'))

    df = df[df.participantsType == 'MEU']
    # df = df[df.participantsType == 'Humans']

    # df = df[df.condition == 0]

    # print(researchpy.crosstab(df['name'], df['condition']))
    # zz
    # df = df[df.condition == 0]
    df["trajLength"] = df.apply(lambda x: len(eval(x['trajectory'])), axis=1)

    # print(researchpy.crosstab(df['beanEaten'], df['trajLength']))
    # zz

    # df = df[(df.trajLength<=9) & (df.trajLength>=7) ]

    df = df[(df.trajLength>=8)]

    machinePolicyPath = os.path.abspath(os.path.join(os.path.join(os.getcwd(), '..'), 'machinePolicy'))
    QDict = pickle.load(open(os.path.join(machinePolicyPath, "noise0commitSnakeGoalGird15_policy.pkl"), "rb"))

    softmaxBeta = 2.5
    softmaxPolicy = SoftmaxPolicy(QDict, softmaxBeta)
    initPrior = [0.5, 0.5]
    goalInfernce = GoalInfernce(initPrior, softmaxPolicy)

    df['goalPosteriorList'] = df.apply(lambda x: goalInfernce(eval(x['trajectory']), eval(x['aimAction']), (x['bean1GridX'], x['bean1GridY']), (x['bean2GridX'], x['bean2GridY'])), axis=1)

    xnew = np.linspace(0., 1., 20)
    df['goalPosterior'] = df.apply(lambda x: calPosterior(x['goalPosteriorList'], xnew), axis=1)

# chosen Step
    # chosenSteps = 7
    # xnew = np.array(list(range(chosenSteps + 1)))
    # df['goalPosterior'] = df.apply(lambda x: calPosteriorByChosenSteps(x['goalPosteriorList'], xnew), axis=1)

    statDF = pd.DataFrame()
    statDF['goalPosterior'] = df.groupby(['name', 'beanEaten']).apply(arrMean, 'goalPosterior')
    statDF = statDF.reset_index()
    eatOldDf = statDF[statDF['beanEaten'] == 1]
    eatNewDf = statDF[statDF['beanEaten'] == 2]

    oldPosterior = np.array(eatOldDf['goalPosterior'].tolist())
    newPosterior = np.array(eatNewDf['goalPosterior'].tolist())

    import mne
    from mne import io
    from mne.stats import permutation_cluster_test
    T_obs, clusters, cluster_p_values, H0 = permutation_cluster_test([oldPosterior, newPosterior], n_permutations=1000, tail=1, out_type='mask')
    print(T_obs)
    print(clusters)
    print(cluster_p_values)



# plotting
    # df = df.loc[:, ["beanEaten", 'goalPosterior', 'decisionSteps']]
    # subjectTypes = df['beanEaten'].unique()
    # dfLists = [df.loc[df.beanEaten == subjectType] for subjectType in subjectTypes]
    # plotDf = pd.concat([pd.concat([pd.DataFrame(list(zip(xnew, row['goalPosterior'], [subjectType] * len(xnew))), columns=['timeStep', 'goalPosterior', 'beanEaten']) for i, row in df.iterrows()]) for df, subjectType in zip(dfLists, subjectTypes)])

    # colorList = [(0.8392156862745098, 0.15294117647058825, 0.1568627450980392),  # red
    #              (0.12156862745098039, 0.4666666666666667, 0.7058823529411765)]
    # ax = sns.lineplot('timeStep', 'goalPosterior', hue='beanEaten', data=plotDf, err_style="band", ci=95, palette=colorList, alpha=0.3)


#
    statsList = []
    stdList = []
    statDFList = []
    for goalPosteriorArrMean in [oldPosterior, newPosterior]:
        goalPosteriorMean = np.mean(goalPosteriorArrMean, axis=0)
        goalPosteriorSem = np.divide(np.std(goalPosteriorArrMean, axis=0, ddof=1), np.sqrt(len(goalPosteriorArrMean)))

        statsList.append(goalPosteriorMean)
        stdList.append(goalPosteriorSem)
        statDFList.append(goalPosteriorArrMean.T)
        degreeOfFreedom = len(goalPosteriorArrMean) - 1  # 20-1

    sns.set_theme(style="white")
    color = (0.56, 0.87, 0.34)  # green
    colorList = [sns.dark_palette(color)[1], sns.dark_palette(color)[-1]]
    fig, ax = plt.subplots()
    plt.rcParams['figure.dpi'] = 200
    xnew = xnew * 100
    lables = ['Old Goal', 'New Goal']

    from scipy.stats import t, norm
    alpha = 0.05
    t_ci = t.ppf(1 - alpha / 2, degreeOfFreedom)  # t(19)=2.093
    for i in range(len(statsList)):
        ci95 = t_ci * stdList[i]
        plt.plot(xnew, statsList[i], label=lables[i], color=colorList[i])
        plt.fill(np.concatenate([xnew, xnew[::-1]]), np.concatenate([statsList[i] - ci95, (statsList[i] + ci95)[::-1]]), alpha=.3, color=colorList[i])

    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')
    plt.tick_params(top=False, bottom=False, left=True, right=False)

    plt.ylim((0.5, 1.01))
    plt.legend(loc='lower right', fontsize=16)
    plt.legend(loc='best', fontsize=12)
    plt.xlabel('Percentage of trajectory (%)', fontsize=14, color='black')
    plt.ylabel('Posterior probability of the reached goal', fontsize=16, color='black')
    # plt.xticks(np.arange(6), ("0%", "20%", "40%", "60%", "80%", "100%"), fontsize=12, color='black')
    plt.xticks(fontsize=12, color='black')
    plt.yticks(fontsize=12, color='black')
    plt.rcParams['svg.fonttype'] = 'none'
    # plt.savefig('/Users/chengshaozhe/Downloads/expS3b0.svg', dpi=600, format='svg')

    plt.show()
