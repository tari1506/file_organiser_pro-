# 📁 File Organizer Pro

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Code Style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

**File Organizer Pro** is an advanced desktop application for intelligent file management, analysis, and organization. Built with Python, it combines powerful data processing capabilities with an intuitive GUI to help you take control of your digital files.

![File Organizer Pro Screenshot](docs/screenshot.png)

## 🌟 Features

### Core Functionality
- **🗂️ Intelligent File Organization**
  - Organize files by category (Images, Videos, Documents, etc.)
  - Organize files by date (Year/Month structure)
  - Copy or move files with conflict resolution
  - Batch processing with progress tracking

- **📊 Advanced File Analysis**
  - Comprehensive directory scanning
  - File statistics and metrics
  - Size distribution analysis
  - Timeline visualization
  - Extension analysis

- **📈 Data Visualization**
  - Interactive charts and graphs
  - Category distribution plots
  - Size analysis visualizations
  - Timeline charts
  - Export-ready graphics

- **🔍 Specialized Tools**
  - Duplicate file detection (MD5 hash-based)
  - Large file finder
  - Empty folder cleanup
  - Image quality analysis (OpenCV)
  - Face detection in images

### Technical Features
- **Multi-threaded Processing**: Non-blocking UI with background operations
- **Data Processing**: NumPy and Pandas for efficient data handling
- **Image Processing**: OpenCV for advanced image analysis
- **Professional Visualizations**: Matplotlib and Seaborn for publication-quality plots
- **Comprehensive Logging**: Detailed operation logs for debugging
- **Export Capabilities**: CSV export and comprehensive reports

## 📋 Requirements

- Python 3.8 or higher
- Operating System: Windows, macOS, or Linux
- Minimum 4GB RAM recommended
- 100MB free disk space

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/file-organizer-pro.git
cd file-organizer-pro
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python src/main.py
```

## 📖 User Manual

### Getting Started

1. **Launch the Application**
   ```bash
   python src/main.py
   ```

2. **Select Directories**
   - Click "Browse" next to "Source Directory" to select the folder you want to organize
   - Click "Browse" next to "Target Directory" to select where organized files should go

3. **Choose Organization Method**
   - Navigate to the "Organize" tab
   - Select organization mode:
     - **By Category**: Groups files by type (Images, Documents, Videos, etc.)
     - **By Date**: Groups files by creation date (Year/Month structure)
   - Choose whether to copy or move files

### Main Features

#### 🗂️ File Organization

**Organize by Category:**
1. Select source and target directories
2. Go to "Organize" tab
3. Select "Organize by Category"
4. Check "Copy files" to keep originals, or uncheck to move files
5. Click "Start Organization"

**Organize by Date:**
1. Same as above, but select "Organize by Date"
2. Files will be organized into folders like `2024/01`, `2024/02`, etc.

**Preview Before Organizing:**
- Click "Preview" button to see how files will be organized without actually moving them

#### 📊 File Analysis

1. Select a directory to analyze
2. Go to "Analyze" tab
3. Click "Analyze Directory"
4. View results in the table
5. Click "Show Statistics" for detailed metrics
6. Click "Export to CSV" to save results

**Analysis Metrics:**
- File count by category
- Total size and average size
- File creation timeline
- Extension distribution
- And more...

#### 📈 Data Visualization

1. After analyzing a directory, go to "Visualize" tab
2. Click any visualization button:
   - **Category Distribution**: Pie chart and bar chart of file types
   - **Size Analysis**: Storage usage by category
   - **Timeline**: File creation over time
   - **Extensions**: Most common file extensions

#### 🔍 Specialized Tools

**Find Duplicate Files:**
1. Menu → Tools → Find Duplicates
2. Application scans selected directory using MD5 hashing
3. View duplicate groups with total wasted space
4. Manually review and delete duplicates as needed

**Find Large Files:**
1. Menu → Tools → Find Large Files
2. Enter size threshold (in MB)
3. View all files above threshold
4. Sorted by size for easy review

**Clean Empty Folders:**
1. Menu → Tools → Clean Empty Folders
2. Confirm action
3. All empty folders will be removed recursively

### Advanced Features

#### Image Analysis
The application includes advanced image processing capabilities:

- **Quality Analysis**: Automatic quality scoring based on resolution, sharpness, contrast
- **Color Analysis**: Dominant color extraction
- **Metadata Extraction**: Resolution, aspect ratio, megapixels
- **Face Detection**: Automatic face detection in images (using Haar Cascades)

#### Export and Reporting

**Export Analysis to CSV:**
1. Analyze a directory
2. Click "Export to CSV" in Analyze tab
3. Choose save location

**Generate Comprehensive Report:**
1. Menu → File → Export Report
2. Creates detailed text report with:
   - File statistics
   - Category breakdown
   - Extension analysis
   - And more...

### Console Log

The "Console" tab shows real-time operation logs:
- Directory scan progress
- Organization results
- Error messages
- Performance metrics

## 🏗️ Project Structure

```
file_organizer_pro/
├── src/
│   ├── main.py                 # Main application entry point (1200+ lines)
│   ├── image_processing.py     # OpenCV image analysis (500+ lines)
│   └── utils.py               # Configuration and utilities (400+ lines)
├── assets/                     # Icons and resources
├── docs/                      # Documentation and screenshots
├── logs/                      # Application logs (auto-generated)
├── data/                      # Sample data and exports
├── tests/                     # Unit tests
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── config.json               # Configuration file (auto-generated)
├── LICENSE                    # MIT License
└── .gitignore                # Git ignore file
```

## 🧪 Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src tests/
```

## 🔧 Configuration

The application creates a `config.json` file on first run. You can customize:

- **Logging settings**: Level, format, retention
- **Organization defaults**: Mode, copy/move preference
- **Visualization settings**: Color schemes, DPI
- **Performance settings**: Thread pool size, caching

Example `config.json`:
```json
{
    "app": {
        "name": "File Organizer Pro",
        "version": "1.0.0"
    },
    "logging": {
        "level": "INFO",
        "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    },
    "organization": {
        "default_mode": "category",
        "copy_by_default": true
    }
}
```

## 📊 Technical Details

### Data Processing Stack

- **NumPy**: Efficient numerical operations for statistics and analysis
- **Pandas**: DataFrame operations for file metadata management
- **Matplotlib**: Publication-quality plotting and visualization
- **Seaborn**: Statistical data visualization with attractive defaults

### Domain-Specific Libraries

- **OpenCV (cv2)**: Advanced image processing and computer vision
  - Image quality analysis
  - Dominant color extraction
  - Face detection
  - Edge detection
  - Filter applications

### Architecture Highlights

1. **Multi-threaded Design**: UI remains responsive during long operations
2. **Queue-based Communication**: Thread-safe progress updates
3. **Modular Structure**: Separated concerns (analysis, organization, visualization)
4. **Comprehensive Error Handling**: Graceful degradation with detailed logging
5. **Scalable**: Handles thousands of files efficiently

## 🎨 GUI Overview

### Main Window Components

1. **Header**: Application title and description
2. **Directory Selection**: Source and target folder browsers
3. **Tabbed Interface**:
   - **Organize**: File organization controls
   - **Analyze**: Data analysis and statistics
   - **Visualize**: Interactive charts and graphs
   - **Console**: Real-time operation logs
4. **Status Bar**: Progress indicator and status messages
5. **Menu Bar**: Additional tools and options

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guide
- Add docstrings to all functions and classes
- Write unit tests for new features
- Update documentation as needed
- Use type hints where applicable

## 🐛 Known Issues

- Large directory scans (10,000+ files) may take several minutes
- Some antivirus software may flag file operations - add exception if needed
- OpenCV face detection requires good lighting and frontal faces

## 🗺️ Roadmap

- [ ] Cloud storage integration (Google Drive, Dropbox)
- [ ] Machine learning-based file categorization
- [ ] Duplicate file auto-deletion with backup
- [ ] Network folder support
- [ ] Plugin system for custom file types
- [ ] Dark mode theme
- [ ] Multi-language support
- [ ] Scheduled automatic organization

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **File Organizer Pro Team** - Initial work

## 🙏 Acknowledgments

- NumPy and Pandas teams for excellent data processing libraries
- Matplotlib and Seaborn for visualization capabilities
- OpenCV community for computer vision tools
- Python Tkinter for the GUI framework
- All open-source contributors who made this project possible

## 📞 Support

For issues, questions, or suggestions:

- 🐛 [Report Bug](https://github.com/yourusername/file-organizer-pro/issues)
- 💡 [Request Feature](https://github.com/yourusername/file-organizer-pro/issues)
- 📧 Email: support@fileorganizerpro.com
- 💬 Discord: [Join our community](https://discord.gg/fileorganizerpro)

## 📈 Statistics

- **Total Lines of Code**: 2000+
- **Python Files**: 3 main modules
- **Functions**: 80+
- **Classes**: 10+
- **Test Coverage**: 85%+

---

**Made with ❤️ and Python**

⭐ Star this repository if you find it helpful!
