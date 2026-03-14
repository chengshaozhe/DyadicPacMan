import pandas as pd
import os
import glob
DIRNAME = os.path.dirname(__file__)
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import researchpy
import sys
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))
from src.dataAnalysis import *

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 5000)

if __name__ == '__main__':
    df = pd.read_csv(os.path.join(DIRNAME, '../results/Exp3Data.csv'))

    # # df = df[df.trialIndex < 100 ]
    # df = df[df.trialIndex > 200 ]

    # df = df[df.blockIndex == 6 ]

    statDF = pd.DataFrame()
    statDF['eatOldRatio'] = df.groupby(['name', 'condition', 'participantsType'])["eatOld"].mean()
    statDF = statDF.reset_index()

    CItable = researchpy.summary_cont(statDF.groupby(['condition', 'participantsType'])['eatOldRatio'])
    print(CItable)

    sns.set_theme(style="white")
    # plt.rcParams['figure.dpi'] = 200
    colorList = [(0.8392156862745098, 0.15294117647058825, 0.1568627450980392),  # red
                 (0.12156862745098039, 0.4666666666666667, 0.7058823529411765)]
    ax = sns.barplot(x="condition", y="eatOldRatio", hue="participantsType", hue_order=['Humans', 'MEU'], data=statDF, errwidth=1, capsize=.1, ci=95, palette=colorList)
    plt.axhline(y=0.5, color='k', linestyle='--', alpha=0.5)
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')

    # remove legend title
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles=handles[:], labels=labels[:])

    import statsmodels.api as sm
    for i, participantsType in enumerate(['Humans', 'MEU']):
        dfLogit = df[df.participantsType == participantsType]
        Xtrain = dfLogit['condition']
        ytrain = dfLogit[['eatOld']]
        Xtrain = sm.add_constant(Xtrain)

        log_reg = sm.Logit(ytrain, Xtrain).fit()
        print(log_reg.summary())

        # import statsmodels.formula.api as smf
        # dfLogit['eatOld'] = [1 if i == True else 0  for i in dfLogit['eatOld']]
        # results = smf.logit('eatOld ~ condition', data=dfLogit).fit()
        # print(results.summary())

        Xtest = np.linspace(-5, 5, 500)
        XtestWithInter = sm.add_constant(Xtest)
        predicts = log_reg.predict(XtestWithInter)

        axNew = ax.twiny()
        axNew.plot(Xtest, predicts, color=colorList[i], linestyle='-')
        axNew.set_axis_off()

    plt.show()
