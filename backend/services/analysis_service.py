import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import os
import logging

logger = logging.getLogger(__name__)

class AnalysisService:
    def __init__(self, dataset_path: str, charts_dir: str):
        self.dataset_path = dataset_path
        self.charts_dir = charts_dir
        self.df = None
        self.df_cleaned = None
        os.makedirs(charts_dir, exist_ok=True)
    
    def load_and_clean_data(self) -> dict:
        """Load dataset, handle missing values, normalize, return cleaning summary."""
        try:
            self.df = pd.read_csv(self.dataset_path)
        except Exception as e:
            logger.error(f"Failed to load data: {e}")
            raise

        total_records = len(self.df)
        missing_before = int(self.df.isnull().sum().sum())
        
        self.df_cleaned = self.df.copy()
        columns_cleaned = []

        # Ensure disaster_type is string
        if 'disaster_type' in self.df_cleaned.columns:
            self.df_cleaned['disaster_type'] = self.df_cleaned['disaster_type'].fillna('Unknown').astype(str)

        # Fill missing casualties with median
        if 'casualties' in self.df_cleaned.columns:
            median_cas = self.df_cleaned['casualties'].median()
            self.df_cleaned['casualties'] = self.df_cleaned['casualties'].fillna(median_cas)
            columns_cleaned.append('casualties')

        # Fill missing economic_loss with mean by disaster_type
        if 'economic_loss' in self.df_cleaned.columns and 'disaster_type' in self.df_cleaned.columns:
            self.df_cleaned['economic_loss'] = self.df_cleaned.groupby('disaster_type')['economic_loss'].transform(
                lambda x: x.fillna(x.mean() if not pd.isna(x.mean()) else 0)
            )
            columns_cleaned.append('economic_loss')
            
        # Fill missing response_time with median by disaster_type
        if 'response_time' in self.df_cleaned.columns and 'disaster_type' in self.df_cleaned.columns:
            self.df_cleaned['response_time'] = self.df_cleaned.groupby('disaster_type')['response_time'].transform(
                lambda x: x.fillna(x.median() if not pd.isna(x.median()) else 0)
            )
            columns_cleaned.append('response_time')

        # Normalize economic_loss and casualties columns (min-max)
        for col in ['economic_loss', 'casualties']:
            if col in self.df_cleaned.columns:
                min_val = self.df_cleaned[col].min()
                max_val = self.df_cleaned[col].max()
                if max_val > min_val:
                    self.df_cleaned[f'{col}_normalized'] = (self.df_cleaned[col] - min_val) / (max_val - min_val)
                    columns_cleaned.append(f'{col}_normalized')
                else:
                    self.df_cleaned[f'{col}_normalized'] = 0.0

        missing_after = int(self.df_cleaned.isnull().sum().sum())

        return {
            "total_records": total_records,
            "missing_before": missing_before,
            "missing_after": missing_after,
            "columns_cleaned": columns_cleaned
        }
    
    def get_summary_statistics(self) -> dict:
        """Return summary stats."""
        if self.df_cleaned is None:
            return {}
            
        df = self.df_cleaned
        
        stats = {
            "total_disasters": len(df),
            "avg_severity": float(df['severity'].mean()) if 'severity' in df.columns else 0.0,
            "total_casualties": float(df['casualties'].sum()) if 'casualties' in df.columns else 0.0,
            "avg_response_time": float(df['response_time'].mean()) if 'response_time' in df.columns else 0.0,
            "most_common_type": df['disaster_type'].mode().iloc[0] if 'disaster_type' in df.columns else "Unknown",
            "disaster_counts": df['disaster_type'].value_counts().to_dict() if 'disaster_type' in df.columns else {},
            "severity_distribution": df['severity'].value_counts().to_dict() if 'severity' in df.columns else {}
        }
        return stats
    
    def get_interactive_charts_data(self) -> dict:
        """Return JSON-serializable aggregated data for frontend Recharts."""
        if self.df_cleaned is None:
            logger.warning("No data cleaned, run load_and_clean_data first.")
            return {}
            
        df = self.df_cleaned
        charts_data = {}
        
        # 1. Disaster Frequency by Type (Bar Chart)
        if 'disaster_type' in df.columns:
            freq = df['disaster_type'].value_counts()
            charts_data['disaster_frequency'] = [
                {"name": str(idx), "value": int(val)} for idx, val in freq.items()
            ]
            
        # 2. Severity Level Distribution (Pie Chart)
        if 'severity' in df.columns:
            sev = df['severity'].value_counts().sort_index()
            charts_data['severity_distribution'] = [
                {"name": f"Level {idx}", "value": int(val)} for idx, val in sev.items()
            ]
            
        # 3. Average Casualties by Type (Bar Chart)
        if 'disaster_type' in df.columns and 'casualties' in df.columns:
            cas_by_type = df.groupby('disaster_type')['casualties'].mean()
            charts_data['casualties_by_type'] = [
                {"name": str(idx), "casualties": float(val)} for idx, val in cas_by_type.items()
            ]
            
        # 4. Economic Loss vs Casualties (Scatter Plot equivalent data)
        if 'casualties' in df.columns and 'economic_loss' in df.columns:
            # For scatter, we return raw points or downsampled points if too large.
            # Downsampling to 100 points max for frontend performance if needed.
            sample_df = df.sample(min(100, len(df))) if len(df) > 100 else df
            charts_data['economic_scatter'] = [
                {
                    "type": str(row['disaster_type']),
                    "casualties": float(row['casualties']),
                    "economic_loss": float(row['economic_loss'])
                }
                for _, row in sample_df.iterrows()
            ]
            
        # 5. Monthly Trends (Line Chart)
        if 'date' in df.columns:
            try:
                dates = pd.to_datetime(df['date'])
                monthly = dates.dt.to_period('M').value_counts().sort_index()
                charts_data['monthly_trends'] = [
                    {"month": str(idx), "count": int(val)} for idx, val in monthly.items()
                ]
            except Exception as e:
                logger.error(f"Error parsing dates for monthly trends: {e}")
                
        # 6. Response Time by Type (Box Plot equivalent -> Return quartiles)
        if 'disaster_type' in df.columns and 'response_time' in df.columns:
            rt_stats = []
            for d_type, group in df.groupby('disaster_type')['response_time']:
                q1 = group.quantile(0.25)
                median = group.median()
                q3 = group.quantile(0.75)
                min_val = group.min()
                max_val = group.max()
                rt_stats.append({
                    "name": str(d_type),
                    "min": float(min_val),
                    "q1": float(q1),
                    "median": float(median),
                    "q3": float(q3),
                    "max": float(max_val)
                })
            charts_data['response_time_stats'] = rt_stats
            
        return charts_data

