import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import cross_val_score
#Step-1: Read Data
housing = pd.read_csv("housing.csv")
housing['income_cat'] = pd.cut(housing['median_income'],
 bins = [0.0,1.5,3.0,4.5,6.0,np.inf],
 labels = [1,2,3,4,5]
 )
#Step- : ShuffleSplit
split = StratifiedShuffleSplit(n_splits = 1, test_size = 0.2,random_state = 42)
for train_index, test_index in split.split(housing, housing['income_cat']):
    strat_train_set = housing.loc[train_index].drop(labels = 'income_cat', axis = 1)
    strat_test_set = housing.loc[test_index].drop(labels = 'income_cat', axis = 1)

#Step- :Copy
housing = strat_train_set.copy()
housing_labels = housing['median_house_value']
housing = housing.drop('median_house_value', axis = 1)
#Step : IN numerical and categorical
num_values = housing.drop('ocean_proximity', axis = 1).columns.tolist()
cat_values = ['ocean_proximity']
#Step- : Pipeline
num_pipeline = Pipeline([
    ('impute', SimpleImputer(strategy = 'median')),
    ('scaler', StandardScaler()),
])
cat_pipeline = Pipeline([
    ('encoder', OneHotEncoder(handle_unknown = 'ignore')),
])

#Step- :Final Pipeline
final_pipeline = ColumnTransformer([
    ('cat_final', cat_pipeline, cat_values),
    ('num_final', num_pipeline, num_values),
])

housing_prepared = final_pipeline.fit_transform(housing)
print(housing_prepared.shape)

#Step-7: Model Prediction

#Linear Regression Model
lin_reg = LinearRegression()
lin_reg.fit(housing_prepared, housing_labels)
lin_preds = lin_reg.predict(housing_prepared)
lin_rmse = root_mean_squared_error(housing_labels, lin_preds)
lin_rmses = -cross_val_score(lin_reg, housing_prepared, housing_labels, scoring = 'neg_root_mean_squared_error', cv = 10)
print(f"The root mean squared error of Linear Regression Model is {pd.Series(lin_rmses).describe()}")

#Decision Tree Model
dec_reg = DecisionTreeRegressor()
dec_reg.fit(housing_prepared, housing_labels)
dec_preds = dec_reg.predict(housing_prepared)
dec_rmse = root_mean_squared_error(housing_labels, dec_preds)
dec_rmses = -cross_val_score(dec_reg, housing_prepared, housing_labels, scoring = 'neg_root_mean_squared_error', cv = 10)
print(f"The root mean square of Decision Tree is {pd.Series(dec_rmses).describe()}")

#Random Forest Model
random_forest_reg = RandomForestRegressor()
random_forest_reg.fit(housing_prepared, housing_labels)
random_forest_preds = random_forest_reg.predict(housing_prepared)
random_forest_rmse = root_mean_squared_error(housing_labels, random_forest_preds)
random_forest_reg_rmses = -cross_val_score(random_forest_reg, housing_prepared, housing_labels, scoring = 'neg_root_mean_squared_error', cv = 10)
print(f"The root mean square of Random Forest Model is {pd.Series(random_forest_reg_rmses).describe()}")