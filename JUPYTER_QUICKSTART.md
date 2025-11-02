# Jupyter Quick Start Guide

A concise reference for getting productive with Jupyter notebooks quickly.

## 🎯 Core Concepts

**Jupyter Notebook** = Interactive document combining:
- **Code cells** - Executable Python code
- **Markdown cells** - Formatted text, equations, images
- **Output cells** - Results, plots, tables

**Key Philosophy**: Iterative, exploratory programming with immediate feedback

## ⚡ Quick Setup

```bash
# Install
pip install jupyter notebook jupyterlab

# Start Notebook
jupyter notebook

# Start Lab (modern interface)
jupyter lab
```

## 🎨 Interface Basics

### Two Modes

1. **Command Mode** (blue border, press `Esc`)
   - Navigate and manipulate cells
   - No text editing

2. **Edit Mode** (green border, press `Enter`)
   - Edit cell content
   - Type code or markdown

### Essential Shortcuts

| Action | Shortcut |
|--------|----------|
| Run cell | `Shift + Enter` |
| Run cell (stay) | `Ctrl + Enter` |
| Insert cell below | `B` (command mode) |
| Insert cell above | `A` (command mode) |
| Delete cell | `D, D` (command mode) |
| Undo delete | `Z` (command mode) |
| Change to code | `Y` (command mode) |
| Change to markdown | `M` (command mode) |
| Show shortcuts | `H` (command mode) |
| Command palette | `Ctrl + Shift + P` |
| Save | `Ctrl + S` |

## 🪄 Magic Commands

Magic commands are special Jupyter features starting with `%` or `%%`:

```python
# Timing
%time sum(range(1000))           # Time single line
%%time                            # Time entire cell
%timeit sum(range(1000))         # Average over multiple runs

# Plotting
%matplotlib inline                # Show plots in notebook
%matplotlib notebook              # Interactive plots

# System commands
!ls                               # Run shell command
!pip install pandas               # Install package

# Auto-reload modules (useful during development)
%load_ext autoreload
%autoreload 2

# Variables
%who                              # List variables
%whos                             # Detailed variable list
%reset                            # Delete all variables

# Debugging
%debug                            # Enter debugger
%pdb on                           # Auto-debug on error

# File operations
%load script.py                   # Load file into cell
%run script.py                    # Execute Python file
%%writefile output.py             # Save cell to file

# Directory
%pwd                              # Print working directory
%cd /path/to/dir                  # Change directory

# Help
%quickref                         # Quick reference
%magic                            # Magic command docs
```

## 📊 Common Patterns

### Standard Setup Cell

```python
# Imports
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Display settings
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 100)

# Plotting
%matplotlib inline
plt.style.use('seaborn-v0_8')
sns.set_palette('husl')

# Reproducibility
np.random.seed(42)
```

### Quick Data Exploration

```python
# Load data
df = pd.read_csv('data.csv')

# Quick look
df.head()                         # First 5 rows
df.tail()                         # Last 5 rows
df.shape                          # Dimensions
df.info()                         # Column types and nulls
df.describe()                     # Statistics
df.isnull().sum()                 # Missing values
df.dtypes                         # Data types
df.columns                        # Column names
```

### Inline Visualization

```python
# Quick plot
df['column'].hist(bins=20)
plt.show()

# Multiple plots
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
df['col1'].plot(ax=axes[0])
df['col2'].plot(ax=axes[1])
plt.tight_layout()
```

## 🎓 Best Practices

### DO ✅

- **Restart & Run All** before sharing - Ensures reproducibility
- **Use markdown cells** - Document your thinking
- **Keep cells small** - One logical operation per cell
- **Name notebooks clearly** - `01_data_cleaning.ipynb`
- **Set random seeds** - `np.random.seed(42)`
- **Use relative paths** - `Path('../data/file.csv')`
- **Clear outputs** before committing - Smaller diffs

### DON'T ❌

- **Run cells out of order** - Leads to confusion
- **Put everything in one cell** - Hard to debug
- **Hardcode paths** - Use variables or config
- **Ignore warnings** - They often indicate issues
- **Commit large outputs** - Clear before git commit
- **Forget to save** - `Ctrl + S` frequently

## 🔍 Debugging Tips

```python
# Print variable value
print(f"Value: {variable}")

# Check type
type(variable)

# Inspect object
dir(object)                       # List attributes
help(function)                    # Show documentation
?function                         # Quick help
??function                        # Source code

# Debug on error
%pdb on                           # Auto-enter debugger

# Manual debugging
import pdb; pdb.set_trace()       # Set breakpoint
```

## 🚀 Productivity Hacks

### Tab Completion
```python
# Type partial name and press Tab
df.gro<Tab>                       # Shows: groupby, groups, etc.
```

### Documentation
```python
# Shift + Tab (in edit mode) - Show function signature
pd.read_csv(<Shift+Tab>)

# ? for help
?pd.read_csv                      # Documentation
??pd.read_csv                     # Source code
```

### Multi-cursor Editing
- `Ctrl + Click` - Add cursor
- `Alt + Drag` - Column selection

### Cell Selection
- `Shift + Up/Down` - Select multiple cells
- `Shift + M` - Merge selected cells

## 📦 Useful Extensions

```bash
# Install extensions
pip install jupyter_contrib_nbextensions
jupyter contrib nbextension install --user

# Popular extensions:
# - Table of Contents
# - Variable Inspector
# - ExecuteTime
# - Code folding
# - Autopep8
```

## 🔄 Converting Notebooks

```bash
# To Python script
jupyter nbconvert --to script notebook.ipynb

# To HTML
jupyter nbconvert --to html notebook.ipynb

# To PDF (requires LaTeX)
jupyter nbconvert --to pdf notebook.ipynb

# To Markdown
jupyter nbconvert --to markdown notebook.ipynb

# Execute and convert
jupyter nbconvert --to html --execute notebook.ipynb
```

## 🐛 Common Issues

### Kernel Won't Start
```bash
# Restart kernel: Kernel → Restart
# Or reinstall kernel
python -m ipykernel install --user
```

### Module Not Found
```bash
# Install in correct environment
!pip install package_name

# Or activate environment first
source venv/bin/activate
pip install package_name
jupyter notebook
```

### Slow Performance
- Clear outputs: Cell → All Output → Clear
- Restart kernel: Kernel → Restart
- Close unused notebooks
- Reduce data size in memory

### Can't Import Local Module
```python
import sys
sys.path.append('..')
from src import my_module
```

## 📚 Next Steps

1. **Practice** - Open `01_example_data_exploration.ipynb`
2. **Explore** - Try different magic commands
3. **Customize** - Configure JupyterLab settings
4. **Learn** - Check README.md for comprehensive resources

## 🔗 Quick Links

- [Official Docs](https://docs.jupyter.org/)
- [Keyboard Shortcuts](https://towardsdatascience.com/jypyter-notebook-shortcuts-bf0101a98330)
- [Magic Commands](https://ipython.readthedocs.io/en/stable/interactive/magics.html)
- [Markdown Guide](https://www.markdownguide.org/basic-syntax/)

---

**Pro Tip**: Press `H` in command mode to see all keyboard shortcuts! 🎯
