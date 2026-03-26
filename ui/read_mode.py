from PyQt5.QtWidgets import QWidget, QVBoxLayout, QSplitter, QListWidget, QListWidgetItem, QTextBrowser, QPushButton
from PyQt5.QtCore import Qt

class ReadModeWidget(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.toc_visible = True
        self.toc_items = []
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Create splitter
        self.splitter = QSplitter(Qt.Horizontal)
        
        # Create TOC widget
        self.toc_widget = QWidget()
        toc_layout = QVBoxLayout(self.toc_widget)
        toc_layout.setContentsMargins(0, 0, 0, 0)
        
        # Create TOC header
        self.toc_header = QWidget()
        header_layout = QVBoxLayout(self.toc_header)
        header_layout.setContentsMargins(10, 10, 10, 0)
        
        # Create TOC title
        self.toc_title = QPushButton("Contents")
        self.toc_title.setStyleSheet('''
            QPushButton {
                font-size: 14px;
                font-weight: 600;
                text-align: left;
                padding: 8px 12px;
                background-color: #f1f1f1;
                border: none;
                border-radius: 4px;
                margin-bottom: 8px;
            }
            QPushButton:hover {
                background-color: #e1e1e1;
            }
        ''')
        self.toc_title.clicked.connect(self.toggle_toc)
        header_layout.addWidget(self.toc_title)
        
        # Create TOC list
        self.toc = QListWidget()
        self.toc.setStyleSheet('''
            QListWidget {
                background-color: #ffffff;
                border: none;
                padding: 0;
            }
            QListWidget::item {
                padding: 6px 12px;
                border: none;
            }
            QListWidget::item:hover {
                background-color: #f0f0f0;
            }
            QListWidget::item:selected {
                background-color: #e3f2fd;
                color: #1976d2;
            }
        ''')
        self.toc.itemClicked.connect(self.jump_to_section)
        toc_layout.addWidget(self.toc_header)
        toc_layout.addWidget(self.toc)
        
        # Create preview
        self.preview = QTextBrowser()
        self.preview.setOpenExternalLinks(True)
        self.preview.setStyleSheet('''
            QTextBrowser {
                background-color: #ffffff;
                border: none;
                padding: 40px;
            }
        ''')
        
        # Add widgets to splitter
        self.splitter.addWidget(self.toc_widget)
        self.splitter.addWidget(self.preview)
        self.splitter.setSizes([200, 800])
        
        layout.addWidget(self.splitter)
    
    def set_preview_html(self, html):
        self.preview.setHtml(html)
    
    def update_toc(self):
        self.toc.clear()
        self.toc_items = []
        
        renderer = self.main_window.get_markdown_renderer()
        toc_entries = renderer.get_toc_entries()
        
        for entry in toc_entries:
            item = QListWidgetItem('  ' * (entry['level'] - 1) + entry['name'])
            item.setData(Qt.UserRole, entry['id'])
            item.setData(Qt.UserRole + 1, entry['level'])
            self.toc.addItem(item)
            self.toc_items.append(item)
    
    def jump_to_section(self, item):
        anchor = item.data(Qt.UserRole)
        if anchor:
            self.preview.scrollToAnchor(anchor)
    
    def toggle_toc(self):
        self.toc_visible = not self.toc_visible
        if self.toc_visible:
            self.splitter.setSizes([200, 800])
        else:
            self.splitter.setSizes([0, 1000])
    
    def apply_language(self):
        # Update TOC title based on language
        if self.main_window.current_language == 'zh_CN':
            self.toc_title.setText("目录")
        else:
            self.toc_title.setText("Contents")
        
        # Update TOC content
        self.update_toc()