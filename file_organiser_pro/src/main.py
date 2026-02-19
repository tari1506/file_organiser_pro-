"""
File Organizer Pro - Advanced Desktop Application
A comprehensive file management system with analytics and visualization
Author: File Organizer Pro Team
Version: 1.0.0
"""

import os
import sys
import shutil
import json
import hashlib
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import threading
import queue

# Data Processing and Visualization
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import seaborn as sns

# GUI Framework
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from tkinter.font import Font

# Image Processing (domain-specific library)
from PIL import Image, ImageTk
import cv2

# Additional utilities
from collections import defaultdict, Counter
import mimetypes


class FileAnalyzer:
    """
    Advanced file analysis engine for processing and categorizing files
    """
    
    def __init__(self):
        """Initialize file analyzer with category mappings"""
        self.categories = {
            'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.ico', '.webp', '.tiff'],
            'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v'],
            'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'],
            'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.tex'],
            'Spreadsheets': ['.xlsx', '.xls', '.csv', '.ods', '.tsv'],
            'Presentations': ['.ppt', '.pptx', '.odp', '.key'],
            'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz'],
            'Code': ['.py', '.java', '.cpp', '.c', '.js', '.html', '.css', '.php', '.rb', '.go', '.rs'],
            'Executables': ['.exe', '.msi', '.app', '.deb', '.rpm', '.dmg'],
            'Data': ['.json', '.xml', '.yaml', '.yml', '.sql', '.db', '.sqlite'],
        }
        
        self.logger = self._setup_logger()
    
    def _setup_logger(self) -> logging.Logger:
        """Setup logging configuration"""
        logger = logging.getLogger('FileAnalyzer')
        logger.setLevel(logging.INFO)
        
        # Create logs directory if it doesn't exist
        log_dir = Path('logs')
        log_dir.mkdir(exist_ok=True)
        
        # File handler
        fh = logging.FileHandler(log_dir / f'file_analyzer_{datetime.now().strftime("%Y%m%d")}.log')
        fh.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        logger.addHandler(fh)
        
        return logger
    
    def get_file_category(self, file_path: str) -> str:
        """
        Determine the category of a file based on its extension
        
        Args:
            file_path: Path to the file
            
        Returns:
            Category name or 'Others'
        """
        ext = Path(file_path).suffix.lower()
        
        for category, extensions in self.categories.items():
            if ext in extensions:
                return category
        
        return 'Others'
    
    def analyze_directory(self, directory: str) -> pd.DataFrame:
        """
        Analyze directory and create comprehensive file statistics
        
        Args:
            directory: Path to directory to analyze
            
        Returns:
            DataFrame with file statistics
        """
        self.logger.info(f"Starting directory analysis: {directory}")
        
        file_data = []
        
        try:
            for root, dirs, files in os.walk(directory):
                for file in files:
                    try:
                        file_path = os.path.join(root, file)
                        
                        # Get file statistics
                        stat_info = os.stat(file_path)
                        
                        file_info = {
                            'name': file,
                            'path': file_path,
                            'size': stat_info.st_size,
                            'size_mb': stat_info.st_size / (1024 * 1024),
                            'extension': Path(file).suffix.lower(),
                            'category': self.get_file_category(file_path),
                            'created': datetime.fromtimestamp(stat_info.st_ctime),
                            'modified': datetime.fromtimestamp(stat_info.st_mtime),
                            'accessed': datetime.fromtimestamp(stat_info.st_atime),
                        }
                        
                        file_data.append(file_info)
                        
                    except (PermissionError, OSError) as e:
                        self.logger.warning(f"Could not access file {file}: {e}")
                        continue
            
            df = pd.DataFrame(file_data)
            self.logger.info(f"Analysis complete. Found {len(df)} files")
            
            return df
            
        except Exception as e:
            self.logger.error(f"Error analyzing directory: {e}")
            return pd.DataFrame()
    
    def get_duplicate_files(self, directory: str) -> Dict[str, List[str]]:
        """
        Find duplicate files based on MD5 hash
        
        Args:
            directory: Path to directory to scan
            
        Returns:
            Dictionary mapping hash to list of duplicate file paths
        """
        self.logger.info("Scanning for duplicate files...")
        
        hash_map = defaultdict(list)
        
        for root, dirs, files in os.walk(directory):
            for file in files:
                try:
                    file_path = os.path.join(root, file)
                    
                    # Calculate MD5 hash
                    file_hash = self._calculate_hash(file_path)
                    hash_map[file_hash].append(file_path)
                    
                except (PermissionError, OSError) as e:
                    self.logger.warning(f"Could not hash file {file}: {e}")
                    continue
        
        # Filter only duplicates
        duplicates = {k: v for k, v in hash_map.items() if len(v) > 1}
        
        self.logger.info(f"Found {len(duplicates)} sets of duplicate files")
        return duplicates
    
    def _calculate_hash(self, file_path: str, block_size: int = 65536) -> str:
        """
        Calculate MD5 hash of a file
        
        Args:
            file_path: Path to file
            block_size: Block size for reading file
            
        Returns:
            MD5 hash string
        """
        md5 = hashlib.md5()
        
        with open(file_path, 'rb') as f:
            while True:
                data = f.read(block_size)
                if not data:
                    break
                md5.update(data)
        
        return md5.hexdigest()
    
    def get_large_files(self, directory: str, threshold_mb: float = 100) -> pd.DataFrame:
        """
        Find files larger than threshold
        
        Args:
            directory: Directory to scan
            threshold_mb: Size threshold in megabytes
            
        Returns:
            DataFrame of large files
        """
        df = self.analyze_directory(directory)
        
        if df.empty:
            return df
        
        large_files = df[df['size_mb'] > threshold_mb].sort_values('size_mb', ascending=False)
        
        self.logger.info(f"Found {len(large_files)} files larger than {threshold_mb}MB")
        return large_files


class FileOrganizer:
    """
    Core file organization engine
    """
    
    def __init__(self, analyzer: FileAnalyzer):
        """
        Initialize file organizer
        
        Args:
            analyzer: FileAnalyzer instance
        """
        self.analyzer = analyzer
        self.logger = logging.getLogger('FileOrganizer')
        self.organized_count = 0
        self.error_count = 0
    
    def organize_by_category(self, source_dir: str, target_dir: str, 
                            copy_mode: bool = True) -> Dict[str, int]:
        """
        Organize files into category-based folders
        
        Args:
            source_dir: Source directory
            target_dir: Target directory for organized files
            copy_mode: If True, copy files; if False, move files
            
        Returns:
            Dictionary with statistics
        """
        self.logger.info(f"Organizing files from {source_dir} to {target_dir}")
        
        stats = defaultdict(int)
        self.organized_count = 0
        self.error_count = 0
        
        # Analyze directory
        df = self.analyzer.analyze_directory(source_dir)
        
        if df.empty:
            return stats
        
        # Create target directory
        Path(target_dir).mkdir(parents=True, exist_ok=True)
        
        # Process each file
        for _, row in df.iterrows():
            try:
                category = row['category']
                source_path = row['path']
                
                # Create category folder
                category_dir = os.path.join(target_dir, category)
                Path(category_dir).mkdir(parents=True, exist_ok=True)
                
                # Determine target path
                file_name = row['name']
                target_path = os.path.join(category_dir, file_name)
                
                # Handle name conflicts
                counter = 1
                base_name, ext = os.path.splitext(file_name)
                while os.path.exists(target_path):
                    file_name = f"{base_name}_{counter}{ext}"
                    target_path = os.path.join(category_dir, file_name)
                    counter += 1
                
                # Copy or move file
                if copy_mode:
                    shutil.copy2(source_path, target_path)
                else:
                    shutil.move(source_path, target_path)
                
                stats[category] += 1
                self.organized_count += 1
                
            except Exception as e:
                self.logger.error(f"Error organizing {row['name']}: {e}")
                self.error_count += 1
                continue
        
        self.logger.info(f"Organization complete. Organized: {self.organized_count}, Errors: {self.error_count}")
        return dict(stats)
    
    def organize_by_date(self, source_dir: str, target_dir: str,
                        date_format: str = "%Y/%m") -> Dict[str, int]:
        """
        Organize files by date (year/month structure)
        
        Args:
            source_dir: Source directory
            target_dir: Target directory
            date_format: Date format for folder structure
            
        Returns:
            Statistics dictionary
        """
        self.logger.info(f"Organizing files by date from {source_dir}")
        
        stats = defaultdict(int)
        df = self.analyzer.analyze_directory(source_dir)
        
        if df.empty:
            return stats
        
        Path(target_dir).mkdir(parents=True, exist_ok=True)
        
        for _, row in df.iterrows():
            try:
                # Get file date
                file_date = row['created']
                date_folder = file_date.strftime(date_format)
                
                # Create date-based folder
                date_dir = os.path.join(target_dir, date_folder)
                Path(date_dir).mkdir(parents=True, exist_ok=True)
                
                # Copy file
                source_path = row['path']
                target_path = os.path.join(date_dir, row['name'])
                
                # Handle conflicts
                counter = 1
                base_name, ext = os.path.splitext(row['name'])
                while os.path.exists(target_path):
                    target_path = os.path.join(date_dir, f"{base_name}_{counter}{ext}")
                    counter += 1
                
                shutil.copy2(source_path, target_path)
                stats[date_folder] += 1
                
            except Exception as e:
                self.logger.error(f"Error organizing {row['name']} by date: {e}")
                continue
        
        return dict(stats)
    
    def clean_empty_folders(self, directory: str) -> int:
        """
        Remove empty folders recursively
        
        Args:
            directory: Directory to clean
            
        Returns:
            Number of folders removed
        """
        removed_count = 0
        
        for root, dirs, files in os.walk(directory, topdown=False):
            for dir_name in dirs:
                dir_path = os.path.join(root, dir_name)
                try:
                    if not os.listdir(dir_path):
                        os.rmdir(dir_path)
                        removed_count += 1
                        self.logger.info(f"Removed empty folder: {dir_path}")
                except OSError:
                    pass
        
        return removed_count


class DataVisualizer:
    """
    Advanced data visualization engine
    """
    
    def __init__(self):
        """Initialize visualizer with seaborn styling"""
        sns.set_style("whitegrid")
        sns.set_palette("husl")
        self.logger = logging.getLogger('DataVisualizer')
    
    def create_category_distribution_plot(self, df: pd.DataFrame) -> Figure:
        """
        Create pie chart and bar chart for category distribution
        
        Args:
            df: DataFrame with file data
            
        Returns:
            Matplotlib Figure
        """
        fig = Figure(figsize=(12, 5))
        
        # Count files by category
        category_counts = df['category'].value_counts()
        
        # Pie chart
        ax1 = fig.add_subplot(121)
        colors = sns.color_palette("husl", len(category_counts))
        ax1.pie(category_counts.values, labels=category_counts.index, autopct='%1.1f%%',
                startangle=90, colors=colors)
        ax1.set_title('File Distribution by Category', fontsize=14, fontweight='bold')
        
        # Bar chart
        ax2 = fig.add_subplot(122)
        category_counts.plot(kind='barh', ax=ax2, color=colors)
        ax2.set_xlabel('Number of Files', fontsize=11)
        ax2.set_ylabel('Category', fontsize=11)
        ax2.set_title('File Count by Category', fontsize=14, fontweight='bold')
        ax2.grid(axis='x', alpha=0.3)
        
        fig.tight_layout()
        return fig
    
    def create_size_distribution_plot(self, df: pd.DataFrame) -> Figure:
        """
        Create size distribution visualization
        
        Args:
            df: DataFrame with file data
            
        Returns:
            Matplotlib Figure
        """
        fig = Figure(figsize=(12, 5))
        
        # Size by category
        ax1 = fig.add_subplot(121)
        category_sizes = df.groupby('category')['size_mb'].sum().sort_values(ascending=False)
        category_sizes.plot(kind='bar', ax=ax1, color=sns.color_palette("rocket", len(category_sizes)))
        ax1.set_xlabel('Category', fontsize=11)
        ax1.set_ylabel('Total Size (MB)', fontsize=11)
        ax1.set_title('Storage Usage by Category', fontsize=14, fontweight='bold')
        ax1.tick_params(axis='x', rotation=45)
        ax1.grid(axis='y', alpha=0.3)
        
        # Size distribution histogram
        ax2 = fig.add_subplot(122)
        # Use log scale for better visualization
        sizes = df['size_mb'][df['size_mb'] > 0]
        ax2.hist(np.log10(sizes + 1), bins=30, color='steelblue', edgecolor='black', alpha=0.7)
        ax2.set_xlabel('Log10(Size in MB + 1)', fontsize=11)
        ax2.set_ylabel('Frequency', fontsize=11)
        ax2.set_title('File Size Distribution', fontsize=14, fontweight='bold')
        ax2.grid(axis='y', alpha=0.3)
        
        fig.tight_layout()
        return fig
    
    def create_timeline_plot(self, df: pd.DataFrame) -> Figure:
        """
        Create timeline visualization of file creation
        
        Args:
            df: DataFrame with file data
            
        Returns:
            Matplotlib Figure
        """
        fig = Figure(figsize=(12, 5))
        
        # Files created over time
        ax1 = fig.add_subplot(121)
        df['created_date'] = pd.to_datetime(df['created']).dt.date
        files_per_day = df['created_date'].value_counts().sort_index()
        
        ax1.plot(files_per_day.index, files_per_day.values, marker='o', 
                linestyle='-', linewidth=2, markersize=4, color='#2E86AB')
        ax1.fill_between(files_per_day.index, files_per_day.values, alpha=0.3, color='#2E86AB')
        ax1.set_xlabel('Date', fontsize=11)
        ax1.set_ylabel('Number of Files', fontsize=11)
        ax1.set_title('Files Created Over Time', fontsize=14, fontweight='bold')
        ax1.tick_params(axis='x', rotation=45)
        ax1.grid(True, alpha=0.3)
        
        # Monthly aggregation
        ax2 = fig.add_subplot(122)
        df['year_month'] = pd.to_datetime(df['created']).dt.to_period('M')
        monthly_files = df['year_month'].value_counts().sort_index()
        
        monthly_files.plot(kind='bar', ax=ax2, color='#A23B72')
        ax2.set_xlabel('Month', fontsize=11)
        ax2.set_ylabel('Number of Files', fontsize=11)
        ax2.set_title('Monthly File Creation', fontsize=14, fontweight='bold')
        ax2.tick_params(axis='x', rotation=45)
        ax2.grid(axis='y', alpha=0.3)
        
        fig.tight_layout()
        return fig
    
    def create_extension_analysis_plot(self, df: pd.DataFrame) -> Figure:
        """
        Create detailed extension analysis
        
        Args:
            df: DataFrame with file data
            
        Returns:
            Matplotlib Figure
        """
        fig = Figure(figsize=(12, 6))
        
        # Top 15 extensions
        ax = fig.add_subplot(111)
        top_extensions = df['extension'].value_counts().head(15)
        
        colors = sns.color_palette("Spectral", len(top_extensions))
        bars = ax.barh(range(len(top_extensions)), top_extensions.values, color=colors)
        ax.set_yticks(range(len(top_extensions)))
        ax.set_yticklabels(top_extensions.index)
        ax.set_xlabel('Number of Files', fontsize=12)
        ax.set_ylabel('File Extension', fontsize=12)
        ax.set_title('Top 15 File Extensions', fontsize=14, fontweight='bold')
        ax.grid(axis='x', alpha=0.3)
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax.text(width, bar.get_y() + bar.get_height()/2, 
                   f'{int(width)}', ha='left', va='center', fontsize=9)
        
        fig.tight_layout()
        return fig


class FileOrganizerGUI:
    """
    Main GUI Application using Tkinter
    """
    
    def __init__(self, root: tk.Tk):
        """
        Initialize GUI application
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("File Organizer Pro - Advanced File Management System")
        self.root.geometry("1400x900")
        
        # Initialize components
        self.analyzer = FileAnalyzer()
        self.organizer = FileOrganizer(self.analyzer)
        self.visualizer = DataVisualizer()
        
        # Variables
        self.source_dir = tk.StringVar()
        self.target_dir = tk.StringVar()
        self.current_df = None
        self.progress_queue = queue.Queue()
        
        # Setup GUI
        self._setup_styles()
        self._create_widgets()
        self._setup_menu()
        
        # Status update timer
        self.root.after(100, self._check_progress)
    
    def _setup_styles(self):
        """Setup custom styles for widgets"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure custom styles
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'), foreground='#2C3E50')
        style.configure('Subtitle.TLabel', font=('Arial', 11, 'bold'), foreground='#34495E')
        style.configure('Action.TButton', font=('Arial', 10), padding=10)
        style.configure('Info.TLabel', font=('Arial', 9), foreground='#7F8C8D')
    
    def _setup_menu(self):
        """Setup application menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Report", command=self._export_report)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Find Duplicates", command=self._find_duplicates)
        tools_menu.add_command(label="Find Large Files", command=self._find_large_files)
        tools_menu.add_command(label="Clean Empty Folders", command=self._clean_empty_folders)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self._show_about)
    
    def _create_widgets(self):
        """Create all GUI widgets"""
        # Main container with padding
        main_container = ttk.Frame(self.root, padding="10")
        main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_container.columnconfigure(0, weight=1)
        main_container.rowconfigure(2, weight=1)
        
        # Header
        self._create_header(main_container)
        
        # Directory selection
        self._create_directory_section(main_container)
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(main_container)
        self.notebook.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        # Create tabs
        self._create_organize_tab()
        self._create_analyze_tab()
        self._create_visualize_tab()
        self._create_console_tab()
        
        # Status bar
        self._create_status_bar(main_container)
    
    def _create_header(self, parent):
        """Create application header"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        title = ttk.Label(header_frame, text="📁 File Organizer Pro", style='Title.TLabel')
        title.grid(row=0, column=0, sticky=tk.W)
        
        subtitle = ttk.Label(header_frame, text="Advanced File Management & Analytics System", 
                            style='Info.TLabel')
        subtitle.grid(row=1, column=0, sticky=tk.W)
    
    def _create_directory_section(self, parent):
        """Create directory selection section"""
        dir_frame = ttk.LabelFrame(parent, text="Directory Selection", padding="10")
        dir_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        dir_frame.columnconfigure(1, weight=1)
        
        # Source directory
        ttk.Label(dir_frame, text="Source Directory:", style='Subtitle.TLabel').grid(
            row=0, column=0, sticky=tk.W, padx=(0, 10))
        ttk.Entry(dir_frame, textvariable=self.source_dir, width=60).grid(
            row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        ttk.Button(dir_frame, text="Browse", command=self._browse_source).grid(
            row=0, column=2)
        
        # Target directory
        ttk.Label(dir_frame, text="Target Directory:", style='Subtitle.TLabel').grid(
            row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(10, 0))
        ttk.Entry(dir_frame, textvariable=self.target_dir, width=60).grid(
            row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 10), pady=(10, 0))
        ttk.Button(dir_frame, text="Browse", command=self._browse_target).grid(
            row=1, column=2, pady=(10, 0))
    
    def _create_organize_tab(self):
        """Create file organization tab"""
        organize_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(organize_frame, text="🗂️  Organize")
        
        # Organization options
        options_frame = ttk.LabelFrame(organize_frame, text="Organization Options", padding="15")
        options_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N), pady=(0, 10))
        
        # Mode selection
        self.org_mode = tk.StringVar(value="category")
        ttk.Radiobutton(options_frame, text="Organize by Category", 
                       variable=self.org_mode, value="category").grid(row=0, column=0, sticky=tk.W)
        ttk.Radiobutton(options_frame, text="Organize by Date", 
                       variable=self.org_mode, value="date").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
        # Copy/Move selection
        self.copy_mode = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Copy files (keep originals)", 
                       variable=self.copy_mode).grid(row=2, column=0, sticky=tk.W, pady=(10, 0))
        
        # Action buttons
        button_frame = ttk.Frame(options_frame)
        button_frame.grid(row=3, column=0, pady=(15, 0))
        
        ttk.Button(button_frame, text="Start Organization", style='Action.TButton',
                  command=self._start_organization).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Preview", command=self._preview_organization).pack(
            side=tk.LEFT, padx=5)
        
        # Results area
        results_frame = ttk.LabelFrame(organize_frame, text="Organization Results", padding="10")
        results_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        organize_frame.rowconfigure(1, weight=1)
        
        self.org_text = scrolledtext.ScrolledText(results_frame, height=20, width=80)
        self.org_text.pack(fill=tk.BOTH, expand=True)
    
    def _create_analyze_tab(self):
        """Create file analysis tab"""
        analyze_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(analyze_frame, text="📊  Analyze")
        
        # Control buttons
        control_frame = ttk.Frame(analyze_frame)
        control_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Button(control_frame, text="Analyze Directory", style='Action.TButton',
                  command=self._analyze_directory).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Export to CSV", command=self._export_csv).pack(
            side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Show Statistics", command=self._show_statistics).pack(
            side=tk.LEFT, padx=5)
        
        # Results table
        table_frame = ttk.Frame(analyze_frame)
        table_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        analyze_frame.rowconfigure(1, weight=1)
        analyze_frame.columnconfigure(0, weight=1)
        
        # Create Treeview
        columns = ('Name', 'Category', 'Size (MB)', 'Extension', 'Modified')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='tree headings', height=20)
        
        # Configure columns
        self.tree.column('#0', width=0, stretch=False)
        self.tree.column('Name', width=250)
        self.tree.column('Category', width=100)
        self.tree.column('Size (MB)', width=100)
        self.tree.column('Extension', width=80)
        self.tree.column('Modified', width=150)
        
        # Configure headings
        for col in columns:
            self.tree.heading(col, text=col, command=lambda c=col: self._sort_treeview(c))
        
        # Scrollbars
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        vsb.grid(row=0, column=1, sticky=(tk.N, tk.S))
        hsb.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)
    
    def _create_visualize_tab(self):
        """Create data visualization tab"""
        visualize_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(visualize_frame, text="📈  Visualize")
        
        # Control buttons
        control_frame = ttk.Frame(visualize_frame)
        control_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Button(control_frame, text="Category Distribution", 
                  command=lambda: self._show_visualization('category')).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Size Analysis", 
                  command=lambda: self._show_visualization('size')).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Timeline", 
                  command=lambda: self._show_visualization('timeline')).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Extensions", 
                  command=lambda: self._show_visualization('extension')).pack(side=tk.LEFT, padx=5)
        
        # Visualization canvas
        self.viz_frame = ttk.Frame(visualize_frame)
        self.viz_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        visualize_frame.rowconfigure(1, weight=1)
        visualize_frame.columnconfigure(0, weight=1)
    
    def _create_console_tab(self):
        """Create console/log tab"""
        console_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(console_frame, text="🖥️  Console")
        
        # Console text area
        self.console_text = scrolledtext.ScrolledText(console_frame, height=25, width=100, 
                                                      bg='#1E1E1E', fg='#00FF00', 
                                                      font=('Courier', 9))
        self.console_text.pack(fill=tk.BOTH, expand=True)
        
        # Add initial message
        self._log_to_console("File Organizer Pro Console Initialized")
        self._log_to_console("Ready for operations...")
    
    def _create_status_bar(self, parent):
        """Create status bar at bottom"""
        status_frame = ttk.Frame(parent, relief=tk.SUNKEN)
        status_frame.grid(row=3, column=0, sticky=(tk.W, tk.E))
        
        self.status_label = ttk.Label(status_frame, text="Ready", style='Info.TLabel')
        self.status_label.pack(side=tk.LEFT, padx=5)
        
        self.progress_bar = ttk.Progressbar(status_frame, length=200, mode='indeterminate')
        self.progress_bar.pack(side=tk.RIGHT, padx=5)
    
    # Event handlers
    def _browse_source(self):
        """Browse for source directory"""
        directory = filedialog.askdirectory()
        if directory:
            self.source_dir.set(directory)
            self._log_to_console(f"Source directory selected: {directory}")
    
    def _browse_target(self):
        """Browse for target directory"""
        directory = filedialog.askdirectory()
        if directory:
            self.target_dir.set(directory)
            self._log_to_console(f"Target directory selected: {directory}")
    
    def _start_organization(self):
        """Start file organization process"""
        source = self.source_dir.get()
        target = self.target_dir.get()
        
        if not source or not target:
            messagebox.showerror("Error", "Please select both source and target directories")
            return
        
        if not os.path.exists(source):
            messagebox.showerror("Error", "Source directory does not exist")
            return
        
        # Confirm action
        mode = "copy" if self.copy_mode.get() else "move"
        if not messagebox.askyesno("Confirm", f"This will {mode} files from:\n{source}\n\nto:\n{target}\n\nContinue?"):
            return
        
        # Run in thread
        thread = threading.Thread(target=self._organize_files_thread, args=(source, target))
        thread.daemon = True
        thread.start()
        
        self.progress_bar.start()
        self.status_label.config(text="Organizing files...")
    
    def _organize_files_thread(self, source: str, target: str):
        """Thread function for file organization"""
        try:
            self._log_to_console(f"\n{'='*60}")
            self._log_to_console("Starting file organization...")
            
            if self.org_mode.get() == "category":
                stats = self.organizer.organize_by_category(source, target, self.copy_mode.get())
            else:
                stats = self.organizer.organize_by_date(source, target)
            
            # Log results
            self._log_to_console("\nOrganization Complete!")
            self._log_to_console(f"Files organized: {self.organizer.organized_count}")
            self._log_to_console(f"Errors: {self.organizer.error_count}")
            self._log_to_console("\nBreakdown by category:")
            
            for category, count in sorted(stats.items(), key=lambda x: x[1], reverse=True):
                self._log_to_console(f"  {category}: {count} files")
            
            self.progress_queue.put(("done", "Organization completed successfully!"))
            
        except Exception as e:
            self._log_to_console(f"ERROR: {str(e)}")
            self.progress_queue.put(("error", str(e)))
    
    def _preview_organization(self):
        """Preview organization without actually moving files"""
        source = self.source_dir.get()
        
        if not source or not os.path.exists(source):
            messagebox.showerror("Error", "Please select a valid source directory")
            return
        
        self._log_to_console("\nGenerating organization preview...")
        
        df = self.analyzer.analyze_directory(source)
        
        if df.empty:
            messagebox.showinfo("Preview", "No files found in directory")
            return
        
        # Show preview
        preview_text = "Organization Preview:\n\n"
        
        if self.org_mode.get() == "category":
            for category in df['category'].unique():
                count = len(df[df['category'] == category])
                preview_text += f"{category}: {count} files\n"
        else:
            df['year_month'] = pd.to_datetime(df['created']).dt.to_period('M')
            for period in df['year_month'].unique():
                count = len(df[df['year_month'] == period])
                preview_text += f"{period}: {count} files\n"
        
        self.org_text.delete(1.0, tk.END)
        self.org_text.insert(1.0, preview_text)
        
        self._log_to_console("Preview generated successfully")
    
    def _analyze_directory(self):
        """Analyze selected directory"""
        source = self.source_dir.get()
        
        if not source or not os.path.exists(source):
            messagebox.showerror("Error", "Please select a valid source directory")
            return
        
        self.progress_bar.start()
        self.status_label.config(text="Analyzing directory...")
        
        # Run in thread
        thread = threading.Thread(target=self._analyze_thread, args=(source,))
        thread.daemon = True
        thread.start()
    
    def _analyze_thread(self, source: str):
        """Thread function for directory analysis"""
        try:
            self._log_to_console(f"\n{'='*60}")
            self._log_to_console(f"Analyzing directory: {source}")
            
            self.current_df = self.analyzer.analyze_directory(source)
            
            if self.current_df.empty:
                self.progress_queue.put(("done", "No files found"))
                return
            
            # Update treeview
            self.root.after(0, self._update_treeview)
            
            self._log_to_console(f"Analysis complete. Found {len(self.current_df)} files")
            self.progress_queue.put(("done", f"Analyzed {len(self.current_df)} files"))
            
        except Exception as e:
            self._log_to_console(f"ERROR: {str(e)}")
            self.progress_queue.put(("error", str(e)))
    
    def _update_treeview(self):
        """Update treeview with current DataFrame"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if self.current_df is None or self.current_df.empty:
            return
        
        # Add new items
        for idx, row in self.current_df.iterrows():
            values = (
                row['name'],
                row['category'],
                f"{row['size_mb']:.2f}",
                row['extension'],
                row['modified'].strftime('%Y-%m-%d %H:%M:%S')
            )
            self.tree.insert('', tk.END, values=values)
    
    def _sort_treeview(self, col):
        """Sort treeview by column"""
        # This is a simplified sort - in production, you'd sort the DataFrame
        items = [(self.tree.set(item, col), item) for item in self.tree.get_children('')]
        items.sort()
        
        for index, (val, item) in enumerate(items):
            self.tree.move(item, '', index)
    
    def _show_visualization(self, viz_type: str):
        """Show selected visualization"""
        if self.current_df is None or self.current_df.empty:
            messagebox.showwarning("Warning", "Please analyze a directory first")
            return
        
        # Clear previous visualization
        for widget in self.viz_frame.winfo_children():
            widget.destroy()
        
        try:
            # Create visualization
            if viz_type == 'category':
                fig = self.visualizer.create_category_distribution_plot(self.current_df)
            elif viz_type == 'size':
                fig = self.visualizer.create_size_distribution_plot(self.current_df)
            elif viz_type == 'timeline':
                fig = self.visualizer.create_timeline_plot(self.current_df)
            elif viz_type == 'extension':
                fig = self.visualizer.create_extension_analysis_plot(self.current_df)
            
            # Embed in Tkinter
            canvas = FigureCanvasTkAgg(fig, master=self.viz_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            self._log_to_console(f"Generated {viz_type} visualization")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create visualization: {str(e)}")
            self._log_to_console(f"Visualization error: {str(e)}")
    
    def _show_statistics(self):
        """Show statistical summary"""
        if self.current_df is None or self.current_df.empty:
            messagebox.showwarning("Warning", "Please analyze a directory first")
            return
        
        # Calculate statistics
        stats_text = "=== File Statistics ===\n\n"
        stats_text += f"Total Files: {len(self.current_df)}\n"
        stats_text += f"Total Size: {self.current_df['size_mb'].sum():.2f} MB\n"
        stats_text += f"Average File Size: {self.current_df['size_mb'].mean():.2f} MB\n"
        stats_text += f"Median File Size: {self.current_df['size_mb'].median():.2f} MB\n"
        stats_text += f"Largest File: {self.current_df['size_mb'].max():.2f} MB\n"
        stats_text += f"Smallest File: {self.current_df['size_mb'].min():.4f} MB\n\n"
        
        stats_text += "=== Category Breakdown ===\n"
        for category, count in self.current_df['category'].value_counts().items():
            percentage = (count / len(self.current_df)) * 100
            stats_text += f"{category}: {count} ({percentage:.1f}%)\n"
        
        stats_text += "\n=== Top 10 File Extensions ===\n"
        for ext, count in self.current_df['extension'].value_counts().head(10).items():
            stats_text += f"{ext}: {count}\n"
        
        # Show in new window
        stats_window = tk.Toplevel(self.root)
        stats_window.title("Statistical Summary")
        stats_window.geometry("500x600")
        
        text_widget = scrolledtext.ScrolledText(stats_window, font=('Courier', 10))
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_widget.insert(1.0, stats_text)
        text_widget.config(state=tk.DISABLED)
    
    def _find_duplicates(self):
        """Find and display duplicate files"""
        source = self.source_dir.get()
        
        if not source or not os.path.exists(source):
            messagebox.showerror("Error", "Please select a valid source directory")
            return
        
        self.progress_bar.start()
        self.status_label.config(text="Searching for duplicates...")
        
        thread = threading.Thread(target=self._find_duplicates_thread, args=(source,))
        thread.daemon = True
        thread.start()
    
    def _find_duplicates_thread(self, source: str):
        """Thread function for finding duplicates"""
        try:
            self._log_to_console("\nSearching for duplicate files...")
            
            duplicates = self.analyzer.get_duplicate_files(source)
            
            if not duplicates:
                self.progress_queue.put(("done", "No duplicate files found"))
                self._log_to_console("No duplicates found")
                return
            
            # Format results
            dup_text = f"Found {len(duplicates)} sets of duplicate files:\n\n"
            total_wasted = 0
            
            for hash_val, files in duplicates.items():
                file_size = os.path.getsize(files[0]) / (1024 * 1024)
                wasted = file_size * (len(files) - 1)
                total_wasted += wasted
                
                dup_text += f"Duplicate set ({len(files)} files, {file_size:.2f} MB each):\n"
                for file in files:
                    dup_text += f"  - {file}\n"
                dup_text += "\n"
            
            dup_text += f"\nTotal wasted space: {total_wasted:.2f} MB"
            
            self._log_to_console(f"Found {len(duplicates)} duplicate sets")
            self._log_to_console(f"Wasted space: {total_wasted:.2f} MB")
            
            # Show in new window
            self.root.after(0, lambda: self._show_duplicates_window(dup_text))
            
            self.progress_queue.put(("done", f"Found {len(duplicates)} duplicate sets"))
            
        except Exception as e:
            self._log_to_console(f"ERROR: {str(e)}")
            self.progress_queue.put(("error", str(e)))
    
    def _show_duplicates_window(self, text: str):
        """Show duplicates in new window"""
        dup_window = tk.Toplevel(self.root)
        dup_window.title("Duplicate Files")
        dup_window.geometry("800x600")
        
        text_widget = scrolledtext.ScrolledText(dup_window, font=('Courier', 9))
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_widget.insert(1.0, text)
        text_widget.config(state=tk.DISABLED)
    
    def _find_large_files(self):
        """Find large files"""
        source = self.source_dir.get()
        
        if not source or not os.path.exists(source):
            messagebox.showerror("Error", "Please select a valid source directory")
            return
        
        # Ask for threshold
        threshold = tk.simpledialog.askfloat("Threshold", "Enter size threshold (MB):", 
                                              initialvalue=100.0, minvalue=1.0)
        
        if threshold is None:
            return
        
        self.progress_bar.start()
        
        thread = threading.Thread(target=self._find_large_files_thread, 
                                 args=(source, threshold))
        thread.daemon = True
        thread.start()
    
    def _find_large_files_thread(self, source: str, threshold: float):
        """Thread function for finding large files"""
        try:
            self._log_to_console(f"\nSearching for files larger than {threshold} MB...")
            
            large_files = self.analyzer.get_large_files(source, threshold)
            
            if large_files.empty:
                self.progress_queue.put(("done", "No large files found"))
                return
            
            # Format results
            result_text = f"Found {len(large_files)} files larger than {threshold} MB:\n\n"
            
            for _, row in large_files.iterrows():
                result_text += f"{row['name']}\n"
                result_text += f"  Size: {row['size_mb']:.2f} MB\n"
                result_text += f"  Path: {row['path']}\n"
                result_text += f"  Category: {row['category']}\n\n"
            
            self._log_to_console(f"Found {len(large_files)} large files")
            
            # Show in window
            self.root.after(0, lambda: self._show_large_files_window(result_text))
            
            self.progress_queue.put(("done", f"Found {len(large_files)} large files"))
            
        except Exception as e:
            self._log_to_console(f"ERROR: {str(e)}")
            self.progress_queue.put(("error", str(e)))
    
    def _show_large_files_window(self, text: str):
        """Show large files in new window"""
        window = tk.Toplevel(self.root)
        window.title("Large Files")
        window.geometry("800x600")
        
        text_widget = scrolledtext.ScrolledText(window, font=('Courier', 9))
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_widget.insert(1.0, text)
        text_widget.config(state=tk.DISABLED)
    
    def _clean_empty_folders(self):
        """Clean empty folders"""
        source = self.source_dir.get()
        
        if not source or not os.path.exists(source):
            messagebox.showerror("Error", "Please select a valid source directory")
            return
        
        if not messagebox.askyesno("Confirm", "This will remove all empty folders. Continue?"):
            return
        
        removed = self.organizer.clean_empty_folders(source)
        
        messagebox.showinfo("Complete", f"Removed {removed} empty folders")
        self._log_to_console(f"Removed {removed} empty folders from {source}")
    
    def _export_csv(self):
        """Export analysis to CSV"""
        if self.current_df is None or self.current_df.empty:
            messagebox.showwarning("Warning", "No data to export")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            self.current_df.to_csv(filename, index=False)
            messagebox.showinfo("Success", f"Data exported to {filename}")
            self._log_to_console(f"Exported data to {filename}")
    
    def _export_report(self):
        """Export comprehensive report"""
        if self.current_df is None or self.current_df.empty:
            messagebox.showwarning("Warning", "Please analyze a directory first")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            with open(filename, 'w') as f:
                f.write("=" * 60 + "\n")
                f.write("FILE ORGANIZER PRO - COMPREHENSIVE REPORT\n")
                f.write("=" * 60 + "\n\n")
                
                f.write(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Directory Analyzed: {self.source_dir.get()}\n\n")
                
                # Statistics
                f.write("STATISTICS\n")
                f.write("-" * 60 + "\n")
                f.write(f"Total Files: {len(self.current_df)}\n")
                f.write(f"Total Size: {self.current_df['size_mb'].sum():.2f} MB\n")
                f.write(f"Average Size: {self.current_df['size_mb'].mean():.2f} MB\n\n")
                
                # Category breakdown
                f.write("CATEGORY BREAKDOWN\n")
                f.write("-" * 60 + "\n")
                for cat, count in self.current_df['category'].value_counts().items():
                    f.write(f"{cat}: {count} files\n")
                
            messagebox.showinfo("Success", f"Report exported to {filename}")
            self._log_to_console(f"Report exported to {filename}")
    
    def _show_about(self):
        """Show about dialog"""
        about_text = """
File Organizer Pro v1.0.0

An advanced file management and analytics system

Features:
• Intelligent file organization by category or date
• Comprehensive file analysis and statistics
• Interactive data visualizations
• Duplicate file detection
• Large file finder
• Export capabilities

Built with Python, Tkinter, NumPy, Pandas, 
Matplotlib, Seaborn, and OpenCV

© 2026 File Organizer Pro Team
        """
        messagebox.showinfo("About File Organizer Pro", about_text)
    
    def _log_to_console(self, message: str):
        """Log message to console"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        log_message = f"[{timestamp}] {message}\n"
        
        self.console_text.insert(tk.END, log_message)
        self.console_text.see(tk.END)
        self.root.update_idletasks()
    
    def _check_progress(self):
        """Check progress queue for updates"""
        try:
            while True:
                status, message = self.progress_queue.get_nowait()
                
                if status == "done":
                    self.progress_bar.stop()
                    self.status_label.config(text=message)
                elif status == "error":
                    self.progress_bar.stop()
                    self.status_label.config(text="Error occurred")
                    messagebox.showerror("Error", message)
                
        except queue.Empty:
            pass
        
        # Schedule next check
        self.root.after(100, self._check_progress)


def main():
    """
    Main application entry point
    """
    # Create root window
    root = tk.Tk()
    
    # Set application icon (if available)
    try:
        root.iconbitmap('assets/icon.ico')
    except:
        pass
    
    # Create application
    app = FileOrganizerGUI(root)
    
    # Start main loop
    root.mainloop()


if __name__ == "__main__":
    main()