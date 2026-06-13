import pandas as pd
from typing import IO, List



def parse_csv_to_dict(csv_file_content: IO, column_names: List[str],
        upper_case_columns: List[str] | None = None, lower_case_columns: List[str] | None = None
    ):
    
    df = pd.read_csv(csv_file_content)
    df.columns = df.columns.str.lower()
    
    for index, column in enumerate(df.columns):
        target_column_name = column_names[index]
        if column.replace(" ", "").lower() != target_column_name.lower():
            raise Exception("Wrong column names!")
        else:
            df.rename(columns={column: target_column_name}, inplace=True)
        
        if (upper_case_columns is not None 
                and target_column_name.lower() in upper_case_columns):
            
            df[target_column_name] = df[target_column_name].str.upper()
        
        elif (lower_case_columns is not None
                and target_column_name.lower() in lower_case_columns):
            
            df[target_column_name] = df[target_column_name].str.lower()
    
    return df.to_dict(orient="records")