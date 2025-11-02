"""
Utility functions for data processing and analysis.

This module contains reusable functions that can be imported into notebooks.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


def get_project_root() -> Path:
    """
    Get the project root directory.
    
    Returns:
        Path: Path to the project root
    """
    return Path(__file__).parent.parent


def load_data(filename: str, data_type: str = 'raw') -> pd.DataFrame:
    """
    Load data from the data directory.
    
    Args:
        filename: Name of the file to load
        data_type: Type of data ('raw', 'processed', or 'external')
        
    Returns:
        pd.DataFrame: Loaded data
    """
    data_dir = get_project_root() / 'data' / data_type
    filepath = data_dir / filename
    
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    
    # Determine file type and load accordingly
    if filepath.suffix == '.csv':
        return pd.read_csv(filepath)
    elif filepath.suffix in ['.xlsx', '.xls']:
        return pd.read_excel(filepath)
    elif filepath.suffix == '.parquet':
        return pd.read_parquet(filepath)
    elif filepath.suffix == '.json':
        return pd.read_json(filepath)
    else:
        raise ValueError(f"Unsupported file type: {filepath.suffix}")


def save_figure(fig: plt.Figure, filename: str, dpi: int = 300) -> None:
    """
    Save a matplotlib figure to the docs directory.
    
    Args:
        fig: Matplotlib figure object
        filename: Name for the saved file
        dpi: Resolution in dots per inch
    """
    output_dir = get_project_root() / 'docs' / 'figures'
    output_dir.mkdir(parents=True, exist_ok=True)
    
    filepath = output_dir / filename
    fig.savefig(filepath, dpi=dpi, bbox_inches='tight')
    print(f"Figure saved to: {filepath}")


def quick_summary(df: pd.DataFrame) -> None:
    """
    Print a quick summary of a DataFrame.
    
    Args:
        df: DataFrame to summarize
    """
    print(f"Shape: {df.shape}")
    print(f"\nData types:\n{df.dtypes}")
    print(f"\nMissing values:\n{df.isnull().sum()}")
    print(f"\nMemory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
