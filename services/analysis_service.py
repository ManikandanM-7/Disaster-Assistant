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
    
    def generate_all_charts(self) -> list:
        """Generate all visualization charts. Returns list of chart filenames."""
        if self.df_cleaned is None:
            logger.warning("No data cleaned, run load_and_clean_data first.")
            return []
            
        sns.set_theme(style="whitegrid")
        charts = []
        charts.append(self._chart_disaster_frequency())
        charts.append(self._chart_severity_distribution())
        charts.append(self._chart_casualties_by_type())
        charts.append(self._chart_economic_loss_scatter())
        charts.append(self._chart_correlation_heatmap())
        charts.append(self._chart_response_time_box())
        charts.append(self._chart_monthly_trends())
        charts.append(self._chart_severity_violin())
        plt.close('all')
        return charts
    
    def _chart_disaster_frequency(self) -> str:
        """Bar chart of disaster frequency by type using Matplotlib."""
        if 'disaster_type' not in self.df_cleaned.columns:
            return ""
            
        fig, ax = plt.subplots(figsize=(10, 6))
        counts = self.df_cleaned['disaster_type'].value_counts()
        
        bars = ax.bar(counts.index, counts.values, color=sns.color_palette("YlOrRd", len(counts)))
        ax.set_title('Disaster Frequency by Type', fontsize=14)
        ax.set_xlabel('Disaster Type')
        ax.set_ylabel('Frequency')
        ax.tick_params(axis='x', rotation=45)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom')
                        
        plt.tight_layout()
        filename = 'disaster_frequency.png'
        fig.savefig(os.path.join(self.charts_dir, filename), dpi=100)
        plt.close(fig)
        return filename
    
    def _chart_severity_distribution(self) -> str:
        """Pie chart of severity level distribution using Matplotlib."""
        if 'severity' not in self.df_cleaned.columns:
            return ""
            
        fig, ax = plt.subplots(figsize=(10, 6))
        counts = self.df_cleaned['severity'].value_counts().sort_index()
        
        # Mapping 1-5 to specific colors
        color_map = {1: '#2ca02c', 2: '#ff7f0e', 3: '#ffbb78', 4: '#d62728', 5: '#8c564b'}
        colors = [color_map.get(k, '#1f77b4') for k in counts.index]
        
        ax.pie(counts.values, labels=counts.index, autopct='%1.1f%%', startangle=90, colors=colors)
        ax.set_title('Severity Level Distribution', fontsize=14)
        
        plt.tight_layout()
        filename = 'severity_distribution.png'
        fig.savefig(os.path.join(self.charts_dir, filename), dpi=100)
        plt.close(fig)
        return filename
    
    def _chart_casualties_by_type(self) -> str:
        """Seaborn bar plot of average casualties by disaster type."""
        if 'disaster_type' not in self.df_cleaned.columns or 'casualties' not in self.df_cleaned.columns:
            return ""
            
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.barplot(data=self.df_cleaned, x='disaster_type', y='casualties', ax=ax, palette="rocket")
        ax.set_title('Average Casualties by Disaster Type', fontsize=14)
        ax.set_xlabel('Disaster Type')
        ax.set_ylabel('Average Casualties')
        ax.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        filename = 'casualties_by_type.png'
        fig.savefig(os.path.join(self.charts_dir, filename), dpi=100)
        plt.close(fig)
        return filename
    
    def _chart_economic_loss_scatter(self) -> str:
        """Scatter plot: casualties vs economic loss, colored by disaster type."""
        if 'casualties' not in self.df_cleaned.columns or 'economic_loss' not in self.df_cleaned.columns:
            return ""
            
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.scatterplot(data=self.df_cleaned, x='casualties', y='economic_loss', 
                        hue='disaster_type' if 'disaster_type' in self.df_cleaned.columns else None,
                        ax=ax, palette="deep", alpha=0.7)
        ax.set_title('Casualties vs Economic Loss', fontsize=14)
        ax.set_xlabel('Casualties')
        ax.set_ylabel('Economic Loss')
        
        plt.tight_layout()
        filename = 'economic_loss_scatter.png'
        fig.savefig(os.path.join(self.charts_dir, filename), dpi=100)
        plt.close(fig)
        return filename
    
    def _chart_correlation_heatmap(self) -> str:
        """Seaborn heatmap of correlation matrix for numerical columns."""
        numeric_cols = ['severity', 'casualties', 'affected_people', 'economic_loss', 'response_time']
        cols = [c for c in numeric_cols if c in self.df_cleaned.columns]
        
        if not cols:
            return ""
            
        fig, ax = plt.subplots(figsize=(10, 6))
        corr_matrix = self.df_cleaned[cols].corr()
        
        sns.heatmap(corr_matrix, annot=True, cmap='RdYlBu_r', ax=ax, vmin=-1, vmax=1, fmt=".2f")
        ax.set_title('Feature Correlation Matrix', fontsize=14)
        
        plt.tight_layout()
        filename = 'correlation_heatmap.png'
        fig.savefig(os.path.join(self.charts_dir, filename), dpi=100)
        plt.close(fig)
        return filename
    
    def _chart_response_time_box(self) -> str:
        """Box plot of response time by disaster type using Seaborn."""
        if 'disaster_type' not in self.df_cleaned.columns or 'response_time' not in self.df_cleaned.columns:
            return ""
            
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.boxplot(data=self.df_cleaned, x='disaster_type', y='response_time', ax=ax, palette="Set2")
        ax.set_title('Response Time Distribution by Disaster Type', fontsize=14)
        ax.set_xlabel('Disaster Type')
        ax.set_ylabel('Response Time')
        ax.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        filename = 'response_time_box.png'
        fig.savefig(os.path.join(self.charts_dir, filename), dpi=100)
        plt.close(fig)
        return filename
    
    def _chart_monthly_trends(self) -> str:
        """Line chart showing disaster count trends by month using Matplotlib."""
        if 'date' not in self.df_cleaned.columns:
            return ""
            
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Try to parse dates and extract months
        try:
            dates = pd.to_datetime(self.df_cleaned['date'])
            monthly_counts = dates.dt.to_period('M').value_counts().sort_index()
            
            monthly_counts.plot(kind='line', ax=ax, marker='o', color='teal', linewidth=2)
            ax.set_title('Monthly Disaster Trends', fontsize=14)
            ax.set_xlabel('Month')
            ax.set_ylabel('Number of Disasters')
            ax.grid(True, linestyle='--', alpha=0.7)
            
        except Exception as e:
            logger.error(f"Error parsing dates for monthly trends: {e}")
            ax.text(0.5, 0.5, 'Error parsing dates', ha='center', va='center')
        
        plt.tight_layout()
        filename = 'monthly_trends.png'
        fig.savefig(os.path.join(self.charts_dir, filename), dpi=100)
        plt.close(fig)
        return filename
    
    def _chart_severity_violin(self) -> str:
        """Violin plot of severity by disaster type using Seaborn."""
        if 'disaster_type' not in self.df_cleaned.columns or 'severity' not in self.df_cleaned.columns:
            return ""
            
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.violinplot(data=self.df_cleaned, x='disaster_type', y='severity', ax=ax, palette="muted", inner="quartile")
        ax.set_title('Severity Distribution by Disaster Type', fontsize=14)
        ax.set_xlabel('Disaster Type')
        ax.set_ylabel('Severity')
        ax.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        filename = 'severity_violin.png'
        fig.savefig(os.path.join(self.charts_dir, filename), dpi=100)
        plt.close(fig)
        return filename
