import pandas as pd
import os
import glob
DIRNAME = os.path.dirname(__file__)
import matplotlib.pyplot as plt
plt.style.use('ggplot')
import numpy as np
from scipy.stats import ttest_ind
import researchpy
import sys
sys.path.append(os.path.join(os.path.join(os.path.dirname(__file__), '..')))
from dataAnalysis import *

if __name__ == '__main__':
    df = pd.read_csv(os.path.join(DIRNAME, '../results/Exp3Data.csv'))
    df['totalSteps'] = df.apply(lambda x: len(eval(x['trajectory'])), axis=1)

    statDF = pd.DataFrame()
    statDF['totalSteps'] = df.groupby(['participantsType', 'name'])["totalSteps"].mean()

    statsTable = researchpy.summary_cont(statDF.groupby(['participantsType'])['totalSteps'])
    print(statsTable)

# test first step resonse time
    df = df[df.condition == 0]
    eatOld = df[df['eatOld'] == 1]  # old
    eatNew = df[df['eatOld'] == 0]
    old = eatOld.groupby('name')['responseTime'].mean()
    new = eatNew.groupby('name')['responseTime'].mean()
    des, res = researchpy.ttest(old, new, paired=True)
    print(des)
    print(res)
