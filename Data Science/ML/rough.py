import os
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier

Model_File = 'model.pkl'
Pipeline_File = 'pipeline.pkl'

def full_pipeline(num_attrbs, cat_attrbs):
    housing = pd.read_csv("")

