from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QStackedWidget
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon

from .edit_mode import EditModeWidget
from .read_mode import ReadModeWidget
from .menu import MenuBar
from config.settings import UI_TEXT
from md_engine.renderer import MarkdownRenderer
from file.operations import FileOperations

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_language = 'zh_CN'
        self.current_file_path = None
        self.is_edit_mode = True
        self.preview_delay_ms = 200
        
        # Initialize components
        self.markdown_renderer = MarkdownRenderer()
        self.file_operations = FileOperations()
        
        # Create UI components
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle(self.text('window_title'))
        self.setGeometry(100, 100, 1100, 800)

        # Notion-style window background
        self.setStyleSheet('''
            QMainWindow {
                background-color: #f7f6f3;
            }
        ''')

        # Create central widget
        self.central_widget = QWidget()
        self.central_widget.setStyleSheet('background-color: #f7f6f3;')
        self.setCentralWidget(self.central_widget)
        self.central_layout = QVBoxLayout(self.central_widget)
        self.central_layout.setContentsMargins(0, 0, 0, 0)
        
        # Create mode stack
        self.mode_stack = QStackedWidget()
        self.central_layout.addWidget(self.mode_stack)
        
        # Create mode widgets
        self.edit_mode = EditModeWidget(self)
        self.read_mode = ReadModeWidget(self)
        
        # Add widgets to stack
        self.mode_stack.addWidget(self.edit_mode)
        self.mode_stack.addWidget(self.read_mode)
        
        # Create menu bar
        self.menu_bar = MenuBar(self)
        self.setMenuBar(self.menu_bar)
        
        # Set initial mode
        self.switch_to_edit_mode()
        self.edit_mode.set_text(self.text('default_text'))
        
        # Apply language
        self.apply_language()
    
    def text(self, key):
        return UI_TEXT[self.current_language][key]
    
    def apply_language(self):
        self.menu_bar.apply_language()
        self.edit_mode.apply_language()
        self.read_mode.apply_language()
        self.update_window_title()
    
    def set_language(self, language_code):
        if language_code == self.current_language:
            return
        
        self.current_language = language_code
        self.apply_language()
        self.update_preview()
    
    def update_window_title(self):
        file_name = (
            self.file_operations.get_file_name(self.current_file_path)
            if self.current_file_path else self.text('untitled')
        )
        mode_text = self.text('mode_edit') if self.is_edit_mode else self.text('mode_read')
        self.setWindowTitle(f"{self.text('window_title')}-{file_name}[{mode_text}]")
    
    def switch_to_edit_mode(self):
        self.is_edit_mode = True
        self.menu_bar.update_mode_button()
        self.mode_stack.setCurrentWidget(self.edit_mode)
        self.update_window_title()
    
    def switch_to_read_mode(self):
        self.is_edit_mode = False
        self.menu_bar.update_mode_button()
        self.update_preview()
        self.mode_stack.setCurrentWidget(self.read_mode)
        self.read_mode.update_toc()
        self.update_window_title()
    
    def toggle_mode(self):
        if self.is_edit_mode:
            self.switch_to_read_mode()
        else:
            self.switch_to_edit_mode()
    
    def update_preview(self):
        text = self.edit_mode.get_text()
        html = self.markdown_renderer.render_markdown(text)
        self.edit_mode.set_preview_html(html)
        self.read_mode.set_preview_html(html)
        
        if not self.is_edit_mode:
            self.read_mode.update_toc()
    
    def open_file(self, file_path):
        try:
            content = self.file_operations.open_file(file_path)
            self.edit_mode.set_text(content)
            self.current_file_path = file_path
            self.update_window_title()
            self.update_preview()
        except Exception as e:
            error_html = f'<html><body><p>{str(e)}</p></body></html>'
            self.edit_mode.set_preview_html(error_html)
            self.read_mode.set_preview_html(error_html)
    
    def save_file(self, file_path):
        try:
            content = self.edit_mode.get_text()
            self.file_operations.save_file(file_path, content)
            self.current_file_path = file_path
            self.update_window_title()
        except Exception as e:
            error_html = f'<html><body><p>{str(e)}</p></body></html>'
            self.edit_mode.set_preview_html(error_html)
            self.read_mode.set_preview_html(error_html)
    
    def get_markdown_renderer(self):
        return self.markdown_renderer