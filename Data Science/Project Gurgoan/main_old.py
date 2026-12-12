import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
df = pd.read_csv('housing.csv')
#step -1
df['income_cat'] = pd.cut(df['median_income'], bins = [0.0,1.5,3.0,4.5,6.0,np.inf],labels = [1,2,3,4,5])
split = StratifiedShuffleSplit(n_splits =1,
                      test_size = 0.2,
                      random_state = 42)
for train_index, test_index in split.split(df, df['income_cat']):
    strat_train_set = df.loc[train_index].drop('income_cat', axis = 1)
    strat_test_set = df.loc[test_index].drop('income_cat',axis = 1)
housing = strat_train_set.copy()

#Step - 2
housing_labels = housing['median_house_value'].copy()
housing = housing.drop('median_house_value',axis = 1)
num_attrbs = housing.drop(labels = 'ocean_proximity', axis = 1).columns.tolist()
cat_attrbs = ['ocean_proximity']
num_pipeline = Pipeline([
    ('impute',SimpleImputer(strategy = 'median')),
    ('scaler', StandardScaler()),
])
#step - 3:
cat_pipeline = Pipeline([
    ('encoder',OneHotEncoder(handle_unknown = 'ignore')),
])
#step - 4
final_pipeline = ColumnTransformer([
    ('num',num_pipeline,num_attrbs),
    ('cat',cat_pipeline,cat_attrbs),
])
housing_prepared = final_pipeline.fit_transform(housing)
# print(pd.DataFrame(housing_prepared),columns = housing.columns,index = housing.index)
print(housing_prepared.shape)