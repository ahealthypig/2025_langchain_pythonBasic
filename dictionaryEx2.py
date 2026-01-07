import operator

trainDic, trainList = {}, []

trainDic = {'Thomas' : '토마스', 'Edward' : '에드워드', 'Henry' : '헨리', 'Gothen' : '고튼'}
trainList = sorted(trainDic.items(), key = operator.itemgetter(1))

print(trainList)