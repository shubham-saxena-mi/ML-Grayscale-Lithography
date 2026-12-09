import csv
import pandas as pd


def load_data(file_path):
    rows_to_skip = get_rows_to_skip(file_path)
    data = pd.read_csv(file_path, skiprows=rows_to_skip)

    return data


def get_rows_to_skip(file_path:str) -> int:
    with open(file_path, 'r') as file:
        reader = csv.reader(file)
        for line_number, line in enumerate(reader):
            if line == ['Data']:
                return line_number+1
            

def drop_redundant_columns(data):
    try:
        data.drop(['Unnamed: 2', 'Unnamed: 3'], axis = 1, inplace =True)
    except KeyError as e:
        raise KeyError(f'Column {e} not found in dataframe')

    return data


def rename_columns(data):
    data.rename(columns = {'Lateral(mm)':'lateral_distance', 'Height Data(nm)':'height', 'Total Profile(nm)': 'height'}, inplace = True)
    print('columns renamed!')

    return data


def get_lateral_dist(data):
    try:
        x = data['lateral_distance']

    except KeyError as e:
        raise KeyError(f'Column {e} not found in dataframe')
    
    return x
    

def get_height(data):
    try:
        y = data['height']
        
    except KeyError as e:
        raise KeyError(f'Column {e} not found in dataframe')
    
    return y
