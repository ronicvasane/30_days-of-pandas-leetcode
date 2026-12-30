# nth highest salary

import pandas as pd

def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:
    col_name = f"getNthHighestSalary({N})"
    
    
    distinct_salaries = employee['salary'].drop_duplicates().sort_values(ascending=False)
    
   
    if N <= 0 or N > len(distinct_salaries):
        return pd.DataFrame({col_name: [None]})
    
    return pd.DataFrame({col_name: [distinct_salaries.iloc[N - 1]]})