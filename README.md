# 🚀 Calvin's Test Streamlit Project

A learning project for Python, Streamlit, and Pandas. This project provides a foundation for building data processing applications with a modern web interface.

## 🎯 Learning Goals

This project is designed to help you learn:

- **Python** - Core programming concepts and data manipulation
- **Streamlit** - Building interactive web applications
- **Pandas** - Data analysis and manipulation
- **File Processing** - Working with CSV, Excel, and PDF files

## 🏗️ Project Structure

```
CalvinsTestStreamlitProject/
├── main.py                 # Entry point
├── requirements.txt        # Python dependencies
├── pyproject.toml         # Modern Python project config
├── .streamlit/
│   ├── config.toml        # Streamlit configuration
│   └── secrets.toml       # API keys and secrets (template)
├── src/
│   ├── __init__.py
│   ├── app.py             # Main Streamlit application
│   ├── core/              # Core business logic (empty - for you to build)
│   ├── utils/             # Utility functions (empty - for you to build)
│   └── config/            # Configuration management (empty - for you to build)
├── tests/                 # Test directory (empty - for you to build)
├── docs/                  # Documentation (empty - for you to build)
└── README.md              # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- pip (Python package installer)

### Installation

1. **Clone or navigate to the project directory:**

   ```bash
   cd CalvinsTestStreamlitProject
   ```

2. **Create a virtual environment (recommended):**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**

   ```bash
   streamlit run main.py
   ```

   Or alternatively:

   ```bash
   python main.py
   ```

5. **Open your browser:**
   The app will be available at `http://localhost:8080`

## 📚 What's Included

### ✅ Ready to Use

- **Basic Streamlit UI** with navigation sidebar
- **File upload functionality** (CSV, Excel, PDF)
- **Session state management** for data persistence
- **Error handling** with detailed error display
- **Settings page** for configuration
- **Project structure** following best practices

### 🔧 Your Tasks (Empty - For You to Build)

1. **File Processing Logic** (`src/app.py` - `process_file()` function)

   - Implement CSV file reading with Pandas
   - Implement Excel file reading with openpyxl
   - Implement PDF text extraction with pdfplumber

2. **Data Analysis** (`src/app.py` - `show_data_analysis_page()` function)

   - Add data visualization with Streamlit charts
   - Implement basic data analysis functions
   - Create interactive data filters

3. **Core Business Logic** (`src/core/` directory)

   - Create data processing classes
   - Implement data validation functions
   - Add data transformation utilities

4. **Utility Functions** (`src/utils/` directory)

   - File handling utilities
   - Data cleaning functions
   - Helper functions for common tasks

5. **Configuration Management** (`src/config/` directory)
   - Settings management
   - Environment variable handling
   - Configuration validation

## 🎓 Learning Path

### Phase 1: Basic File Processing

1. Start with CSV file reading using Pandas
2. Add basic data display and preview
3. Implement simple data filtering

### Phase 2: Advanced File Types

1. Add Excel file support
2. Implement PDF text extraction
3. Handle different file formats gracefully

### Phase 3: Data Analysis

1. Add data visualization charts
2. Implement basic statistics
3. Create interactive data exploration

### Phase 4: Advanced Features

1. Add data export functionality
2. Implement data validation
3. Add error recovery mechanisms

## 🔧 Development Tips

### Streamlit Best Practices

- Use `st.session_state` for data persistence
- Implement proper error handling
- Use `st.cache_data` for expensive operations
- Organize code into functions for reusability

### Pandas Tips

- Use `pd.read_csv()` for CSV files
- Use `pd.read_excel()` for Excel files
- Handle missing data with `.fillna()` or `.dropna()`
- Use `.head()` and `.tail()` for data preview

### Python Tips

- Use type hints for better code documentation
- Implement proper exception handling
- Follow PEP 8 style guidelines
- Write docstrings for functions

## 🐛 Troubleshooting

### Common Issues

1. **Port already in use:**

   ```bash
   streamlit run main.py --server.port 8081
   ```

2. **Dependencies not found:**

   ```bash
   pip install --upgrade -r requirements.txt
   ```

3. **Virtual environment issues:**
   ```bash
   python -m venv venv --clear
   source venv/bin/activate
   pip install -r requirements.txt
   ```

## 📖 Resources

### Documentation

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Python Documentation](https://docs.python.org/)

### Tutorials

- [Streamlit Tutorial](https://docs.streamlit.io/knowledge-base/tutorials)
- [Pandas Tutorial](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html)

## 🤝 Contributing

This is a learning project, but feel free to:

- Experiment with different approaches
- Add new features
- Improve the existing code
- Share your learnings

## 📄 License

This project is for educational purposes. Feel free to use and modify as needed for learning.

---

**Happy Coding! 🚀**
