# Camara Data - Jupyter Notebook Project

A well-structured Jupyter notebook project following best practices for data science and analysis.

## 📁 Project Structure

```
camara-data/
├── notebooks/              # Jupyter notebooks
│   ├── 00_template.ipynb  # Template for new notebooks
│   └── 01_example_data_exploration.ipynb
├── data/                   # Data files (not tracked by git by default)
│   ├── raw/               # Original, immutable data
│   ├── processed/         # Cleaned and transformed data
│   └── external/          # Data from external sources
├── src/                    # Source code and utilities
│   ├── __init__.py
│   └── utils.py           # Helper functions
├── tests/                  # Unit tests
├── docs/                   # Documentation and figures
├── requirements.txt        # Python dependencies
├── pyproject.toml         # Tool configurations
├── Makefile               # Convenient commands
└── .gitignore             # Git ignore rules
```

## 🚀 Getting Started

### 1. Set Up Environment

Create a virtual environment and install dependencies:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

Or use the Makefile:
```bash
make setup
make install
```

### 2. Start Jupyter

Launch Jupyter Notebook:
```bash
jupyter notebook
# or
make jupyter
```

Launch JupyterLab (recommended):
```bash
jupyter lab
# or
make lab
```

### 3. Create Your First Notebook

Use `notebooks/00_template.ipynb` as a starting point for new notebooks. Follow the naming convention:
- `00_`, `01_`, `02_`, etc. for sequential analysis
- Descriptive names: `03_customer_segmentation.ipynb`

## 📚 Best Practices

### Notebook Organization

1. **Use descriptive titles and headers** - Make notebooks self-documenting
2. **Add metadata** - Include author, date, and purpose at the top
3. **Structure with sections** - Use markdown headers to organize content
4. **Clear cell outputs** - Before committing, consider clearing outputs for cleaner diffs
5. **Keep notebooks focused** - One notebook = one analysis/task

### Code Quality

1. **Import organization** - Group imports: standard library, third-party, local
2. **Use functions** - Extract reusable code to `src/` modules
3. **Add comments** - Explain why, not what
4. **Follow PEP 8** - Use consistent formatting (black/isort included)
5. **Set random seeds** - For reproducibility: `np.random.seed(42)`

### Data Management

1. **Never commit large data files** - Use `.gitignore` appropriately
2. **Document data sources** - Add README in data directories
3. **Keep raw data immutable** - Never modify files in `data/raw/`
4. **Version processed data** - Use timestamps or version numbers

### Reproducibility

1. **Pin dependencies** - Specify versions in `requirements.txt`
2. **Use relative paths** - Via `pathlib.Path` for cross-platform compatibility
3. **Document environment** - Include Python version (`.python-version`)
4. **Clear execution order** - Restart kernel and run all cells before sharing

## 🛠️ Useful Commands

```bash
# Format code
make format

# Run linter
make lint

# Clean cache files
make clean

# Run tests
make test

# Convert notebook to Python script
jupyter nbconvert --to script notebooks/your_notebook.ipynb

# Convert notebook to HTML
jupyter nbconvert --to html notebooks/your_notebook.ipynb

# Convert notebook to PDF (requires LaTeX)
jupyter nbconvert --to pdf notebooks/your_notebook.ipynb
```

## 📖 Essential Documentation & Resources

### Official Documentation

- **[Jupyter Documentation](https://docs.jupyter.org/en/latest/)** - Official Jupyter docs
- **[JupyterLab Documentation](https://jupyterlab.readthedocs.io/)** - JupyterLab user guide
- **[IPython Documentation](https://ipython.readthedocs.io/)** - IPython features and magic commands

### Best Practices & Guides

- **[Jupyter Notebook Best Practices](https://www.dataquest.io/blog/jupyter-notebook-tips-tricks-shortcuts/)** - Comprehensive tips and tricks
- **[Reproducible Data Science](https://www.practicaldatascience.org/html/jupyter_best_practices.html)** - Best practices for reproducibility
- **[Netflix Notebook Innovation](https://netflixtechblog.com/notebook-innovation-591ee3221233)** - How Netflix uses notebooks at scale
- **[Cookiecutter Data Science](https://drivendata.github.io/cookiecutter-data-science/)** - Project structure philosophy

### Tutorials & Learning

- **[Jupyter Tutorial (Official)](https://jupyter-notebook.readthedocs.io/en/stable/examples/Notebook/examples_index.html)** - Official examples
- **[Real Python Jupyter Guide](https://realpython.com/jupyter-notebook-introduction/)** - Beginner-friendly introduction
- **[DataCamp Jupyter Tutorial](https://www.datacamp.com/tutorial/tutorial-jupyter-notebook)** - Interactive tutorial
- **[Jupyter Notebook for Beginners](https://www.dataquest.io/blog/jupyter-notebook-tutorial/)** - Step-by-step guide

### Advanced Topics

- **[Jupyter Book](https://jupyterbook.org/)** - Create publication-quality books from notebooks
- **[nbdev](https://nbdev.fast.ai/)** - Develop Python libraries in notebooks
- **[Papermill](https://papermill.readthedocs.io/)** - Parameterize and execute notebooks
- **[nbconvert](https://nbconvert.readthedocs.io/)** - Convert notebooks to other formats
- **[JupyterHub](https://jupyter.org/hub)** - Multi-user notebook servers

### Extensions & Tools

- **[Jupyter Extensions](https://jupyter-contrib-nbextensions.readthedocs.io/)** - Community extensions
- **[JupyterLab Extensions](https://jupyterlab.readthedocs.io/en/stable/user/extensions.html)** - Extend JupyterLab
- **[nbdime](https://nbdime.readthedocs.io/)** - Better notebook diffs and merges
- **[jupytext](https://jupytext.readthedocs.io/)** - Pair notebooks with text files

### Data Science Libraries

- **[Pandas Documentation](https://pandas.pydata.org/docs/)** - Data manipulation
- **[NumPy Documentation](https://numpy.org/doc/)** - Numerical computing
- **[Matplotlib Documentation](https://matplotlib.org/stable/contents.html)** - Plotting
- **[Seaborn Documentation](https://seaborn.pydata.org/)** - Statistical visualization
- **[Scikit-learn Documentation](https://scikit-learn.org/stable/)** - Machine learning

### Magic Commands Reference

Jupyter has powerful "magic commands" that start with `%` or `%%`:

```python
%lsmagic              # List all magic commands
%time                 # Time execution of a single statement
%%time                # Time execution of entire cell
%timeit               # Average time over multiple runs
%matplotlib inline    # Display plots inline
%load_ext autoreload  # Auto-reload modules
%autoreload 2         # Reload all modules before execution
%who                  # List all variables
%whos                 # Detailed list of variables
%pwd                  # Print working directory
%cd                   # Change directory
%run script.py        # Run Python script
%debug                # Activate debugger
%pdb                  # Automatic debugger on exception
```

### Keyboard Shortcuts

**Command Mode (press Esc):**
- `A` - Insert cell above
- `B` - Insert cell below
- `D, D` - Delete cell
- `M` - Change to markdown
- `Y` - Change to code
- `Shift + Enter` - Run cell and select below
- `Ctrl + Enter` - Run cell
- `Alt + Enter` - Run cell and insert below

**Edit Mode (press Enter):**
- `Ctrl + Shift + -` - Split cell at cursor
- `Tab` - Code completion
- `Shift + Tab` - Tooltip/documentation

## 🔧 Troubleshooting

### Kernel Issues
```bash
# List available kernels
jupyter kernelspec list

# Install Python kernel
python -m ipykernel install --user --name=myenv

# Remove kernel
jupyter kernelspec uninstall myenv
```

### Clear All Outputs
```bash
jupyter nbconvert --clear-output --inplace notebooks/*.ipynb
```

### Fix Import Issues
Make sure your virtual environment is activated and the project root is in Python path:
```python
import sys
from pathlib import Path
sys.path.append(str(Path.cwd().parent))
```

## 📝 Contributing

When contributing notebooks:
1. Follow the template structure
2. Clear outputs before committing (optional)
3. Run `make format` to format code
4. Add descriptive commit messages
5. Document any new dependencies

## 📄 License

[Add your license here]

## 👤 Author

[Add your information here]

---

**Happy Analyzing! 📊**
