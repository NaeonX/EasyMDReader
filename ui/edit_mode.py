from PyQt5.QtWidgets import QWidget, QVBoxLayout, QSplitter, QTextEdit, QTextBrowser, QFrame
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
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(0)

        # Notion-style warm background
        self.setStyleSheet('background-color: #f7f6f3;')

        # Create splitter
        self.splitter = QSplitter(Qt.Horizontal)
        self.splitter.setStyleSheet('''
            QSplitter {
                background-color: #f7f6f3;
            }
            QSplitter::handle {
                background-color: #e8e5e0;
                width: 1px;
                margin: 12px 4px;
            }
        ''')

        # Editor container with rounded corners
        self.editor_container = QFrame()
        self.editor_container.setStyleSheet('''
            QFrame {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e8e5e0;
            }
        ''')
        editor_layout = QVBoxLayout(self.editor_container)
        editor_layout.setContentsMargins(4, 4, 4, 4)

        # Create editor
        self.editor = QTextEdit()
        self.editor.setStyleSheet('''
            QTextEdit {
                font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
                font-size: 14px;
                line-height: 1.6;
                padding: 20px;
                background-color: #ffffff;
                border: none;
                border-radius: 10px;
                color: #37352f;
                selection-background-color: #2eaadc40;
            }
            QScrollBar:vertical {
                background: transparent;
                width: 8px;
                margin: 4px 0;
            }
            QScrollBar::handle:vertical {
                background: #d3d1cb;
                border-radius: 4px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: #b4b2ad;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0;
            }
        ''')
        self.editor.textChanged.connect(self.schedule_preview_update)
        editor_layout.addWidget(self.editor)

        # Preview container with rounded corners
        self.preview_container = QFrame()
        self.preview_container.setStyleSheet('''
            QFrame {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e8e5e0;
                margin-left: 4px;
            }
        ''')
        preview_layout = QVBoxLayout(self.preview_container)
        preview_layout.setContentsMargins(4, 4, 4, 4)

        # Create preview
        self.preview = QTextBrowser()
        self.preview.setOpenExternalLinks(True)
        self.preview.setStyleSheet('''
            QTextBrowser {
                background-color: #ffffff;
                border: none;
                border-radius: 10px;
                padding: 20px;
            }
            QScrollBar:vertical {
                background: transparent;
                width: 8px;
                margin: 4px 0;
            }
            QScrollBar::handle:vertical {
                background: #d3d1cb;
                border-radius: 4px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: #b4b2ad;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0;
            }
        ''')
        preview_layout.addWidget(self.preview)

        # Add containers to splitter
        self.splitter.addWidget(self.editor_container)
        self.splitter.addWidget(self.preview_container)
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
