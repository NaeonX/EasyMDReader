from PyQt5.QtWidgets import QWidget, QVBoxLayout, QSplitter, QTextEdit, QTextBrowser
from PyQt5.QtCore import Qt, QTimer

class EditModeWidget(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.preview_timer = QTimer(self)
        self.preview_timer.setSingleShot(True)
        self.preview_timer.timeout.connect(self.main_window.update_preview)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Create splitter
        self.splitter = QSplitter(Qt.Horizontal)
        
        # Create editor
        self.editor = QTextEdit()
        self.editor.setStyleSheet('''
            QTextEdit {
                font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
                font-size: 14px;
                line-height: 1.5;
                padding: 16px;
                background-color: #ffffff;
                border: none;
            }
        ''')
        self.editor.textChanged.connect(self.schedule_preview_update)
        
        # Create preview
        self.preview = QTextBrowser()
        self.preview.setOpenExternalLinks(True)
        self.preview.setStyleSheet('''
            QTextBrowser {
                background-color: #f9f9f9;
                border: none;
                padding: 20px;
            }
        ''')
        
        # Add widgets to splitter
        self.splitter.addWidget(self.editor)
        self.splitter.addWidget(self.preview)
        self.splitter.setSizes([500, 500])
        
        layout.addWidget(self.splitter)
    
    def set_text(self, text):
        self.editor.setPlainText(text)
    
    def get_text(self):
        return self.editor.toPlainText()
    
    def set_preview_html(self, html):
        self.preview.setHtml(html)
    
    def schedule_preview_update(self):
        self.preview_timer.start(self.main_window.preview_delay_ms)
    
    def apply_language(self):
        # No language-specific UI elements in edit mode
        pass