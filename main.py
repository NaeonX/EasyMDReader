import sys
import os
import ctypes

# Hide console window for Windows
if os.name == 'nt':
    ctypes.windll.kernel32.SetConsoleTitleW('EasyMDReader')
    ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)

from PyQt5.QtWidgets import QApplication, QMainWindow, QTextEdit, QSplitter, QAction, QFileDialog, QToolBar, QPushButton, QVBoxLayout, QWidget, QListWidget, QListWidgetItem, QStackedWidget, QTextBrowser
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QIcon
import markdown
from pygments.formatters import HtmlFormatter

class MarkdownReader(QMainWindow):
    def __init__(self):
        super().__init__()
        self.is_edit_mode = True
        self.preview_delay_ms = 200
        self.preview_timer = QTimer(self)
        self.preview_timer.setSingleShot(True)
        self.preview_timer.timeout.connect(self.update_preview)
        self.default_text = (
            '# Welcome to EasyMDReader\n\n'
            'This is a lightweight Markdown reader and editor.\n\n'
            '## Features\n'
            '- Markdown editing\n'
            '- Real-time preview\n'
            '- Syntax highlighting\n'
            '- File operations\n'
            '- Mode switching'
        )
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle('EasyMDReader')
        self.setGeometry(100, 100, 1000, 800)
        
        # Create central widget
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.central_layout = QVBoxLayout(self.central_widget)
        self.central_layout.setContentsMargins(0, 0, 0, 0)
        self.mode_stack = QStackedWidget()
        self.central_layout.addWidget(self.mode_stack)
        
        # Create layouts for different modes
        self.create_edit_mode_layout()
        self.create_read_mode_layout()
        
        # Create toolbar
        self.create_toolbar()
        
        # Connect editor text change to preview update
        self.editor.textChanged.connect(self.schedule_preview_update)

        # Set initial mode to edit mode without blocking on a first render.
        self.switch_to_edit_mode()
        self.editor.setPlainText(self.default_text)
        self.edit_preview.setHtml('<html><body><p>Loading preview...</p></body></html>')
        self.read_preview.setHtml('<html><body><p>Loading preview...</p></body></html>')
        QTimer.singleShot(0, self.update_preview)
    
    def create_edit_mode_layout(self):
        self.edit_page = QWidget()
        edit_layout = QVBoxLayout(self.edit_page)
        edit_layout.setContentsMargins(0, 0, 0, 0)

        # Create splitter for edit mode
        self.edit_splitter = QSplitter(Qt.Horizontal)
        
        # Create editor and preview widgets
        self.editor = QTextEdit()
        self.edit_preview = QTextBrowser()
        self.edit_preview.setOpenExternalLinks(True)
        
        # Add widgets to splitter
        self.edit_splitter.addWidget(self.editor)
        self.edit_splitter.addWidget(self.edit_preview)
        self.edit_splitter.setSizes([500, 500])
        edit_layout.addWidget(self.edit_splitter)
        self.mode_stack.addWidget(self.edit_page)
    
    def create_read_mode_layout(self):
        self.read_page = QWidget()
        read_layout = QVBoxLayout(self.read_page)
        read_layout.setContentsMargins(0, 0, 0, 0)

        # Create splitter for read mode
        self.read_splitter = QSplitter(Qt.Horizontal)
        
        # Create table of contents and preview widgets
        self.toc = QListWidget()
        self.read_preview = QTextBrowser()
        self.read_preview.setOpenExternalLinks(True)
        
        # Add widgets to splitter
        self.read_splitter.addWidget(self.toc)
        self.read_splitter.addWidget(self.read_preview)
        self.read_splitter.setSizes([200, 800])
        read_layout.addWidget(self.read_splitter)
        self.mode_stack.addWidget(self.read_page)
        
        # Connect TOC item click to jump to section
        self.toc.itemClicked.connect(self.jump_to_section)
    
    def create_toolbar(self):
        toolbar = QToolBar()
        self.addToolBar(toolbar)
        
        # Open file action
        open_action = QAction('Open', self)
        open_action.triggered.connect(self.open_file)
        toolbar.addAction(open_action)
        
        # Save file action
        save_action = QAction('Save', self)
        save_action.triggered.connect(self.save_file)
        toolbar.addAction(save_action)
        
        # Mode switch button
        self.mode_button = QPushButton('Switch to Read Mode')
        self.mode_button.clicked.connect(self.toggle_mode)
        toolbar.addWidget(self.mode_button)
    
    def update_preview(self):
        text = self.editor.toPlainText()
        html = self.render_markdown(text)
        self.edit_preview.setHtml(html)
        self.read_preview.setHtml(html)

        if not self.is_edit_mode:
            self.update_toc()

    def schedule_preview_update(self):
        self.preview_timer.start(self.preview_delay_ms)
    
    def toggle_mode(self):
        if self.is_edit_mode:
            self.switch_to_read_mode()
        else:
            self.switch_to_edit_mode()
    
    def switch_to_edit_mode(self):
        self.is_edit_mode = True
        self.mode_button.setText('Switch to Read Mode')
        self.mode_stack.setCurrentWidget(self.edit_page)
    
    def switch_to_read_mode(self):
        self.is_edit_mode = False
        self.mode_button.setText('Switch to Edit Mode')
        self.update_preview()
        self.mode_stack.setCurrentWidget(self.read_page)
    
    def update_toc(self):
        self.toc.clear()
        for entry in getattr(self, 'toc_entries', []):
            item = QListWidgetItem('  ' * (entry['level'] - 1) + entry['name'])
            item.setData(Qt.UserRole, entry['id'])
            self.toc.addItem(item)
    
    def jump_to_section(self, item):
        anchor = item.data(Qt.UserRole)
        if anchor:
            self.read_preview.scrollToAnchor(anchor)
    
    def render_markdown(self, text):
        css = HtmlFormatter().get_style_defs('.codehilite')
        renderer = markdown.Markdown(extensions=['fenced_code', 'codehilite', 'toc'])
        html = renderer.convert(text)
        self.toc_entries = []

        def collect_toc_entries(tokens):
            for token in tokens:
                self.toc_entries.append({
                    'name': token.get('name', ''),
                    'id': token.get('id', ''),
                    'level': token.get('level', 1),
                })
                collect_toc_entries(token.get('children', []))

        collect_toc_entries(getattr(renderer, 'toc_tokens', []))

        complete_html = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        h1, h2, h3, h4, h5, h6 { color: #333; }
        pre { background: #f4f4f4; padding: 10px; border-radius: 5px; }
        code { background: #f4f4f4; padding: 2px 4px; border-radius: 3px; }
        ''' + css + '''
    </style>
</head>
<body>
    ''' + html + '''
</body>
</html>'''
        
        return complete_html
    
    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, 'Open Markdown File', '', 'Markdown Files (*.md);;All Files (*)')
        if file_path:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                self.editor.setPlainText(content)
    
    def save_file(self):
        file_path, _ = QFileDialog.getSaveFileName(self, 'Save Markdown File', '', 'Markdown Files (*.md);;All Files (*)')
        if file_path:
            content = self.editor.toPlainText()
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), 'assets', 'app.ico')))
    window = MarkdownReader()
    window.setWindowIcon(app.windowIcon())
    window.show()
    sys.exit(app.exec_())
