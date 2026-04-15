import pandas as pd

class ROIEngine:
    def __init__(self, data_path="data/universities.csv"):
        self.df = pd.read_csv(data_path)

    def calculate_roi(self, university_name):
        uni_data = self.df[self.df['university_name'] == university_name]
        if uni_data.empty:
            return None
        
        fees = int(uni_data['annual_tuition_fee_inr'].values[0])
        salary = int(uni_data['avg_starting_salary_inr'].values[0])
        
        return {
            "tuition": fees,
            "salary": salary,
            "score": round(salary / fees, 2)
        }