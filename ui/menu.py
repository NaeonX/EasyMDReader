from PyQt5.QtWidgets import QMenuBar, QAction, QActionGroup, QPushButton, QFileDialog
from PyQt5.QtCore import Qt

class MenuBar(QMenuBar):
    def __init__(self, main_window):
        super().__init__(main_window)
        self.main_window = main_window
        self.init_menu()
    
    def init_menu(self):
        # File menu
        self.file_menu = self.addMenu(self.main_window.text('file'))
        
        self.open_action = QAction(self.main_window.text('open'), self)
        self.open_action.triggered.connect(self.open_file_dialog)
        self.file_menu.addAction(self.open_action)
        
        self.save_action = QAction(self.main_window.text('save'), self)
        self.save_action.triggered.connect(self.save_file_dialog)
        self.file_menu.addAction(self.save_action)
        
        self.file_menu.addSeparator()
        
        self.close_action = QAction(self.main_window.text('close_app'), self)
        self.close_action.triggered.connect(self.main_window.close)
        self.file_menu.addAction(self.close_action)
        
        # About menu
        self.about_menu = self.addMenu(self.main_window.text('about'))
        
        self.version_action = QAction(self.main_window.text('version'), self)
        self.version_action.setEnabled(False)
        self.about_menu.addAction(self.version_action)
        
        # Language menu
        self.language_menu = self.about_menu.addMenu(self.main_window.text('language'))
        self.language_action_group = QActionGroup(self)
        self.language_action_group.setExclusive(True)
        
        self.language_en_action = QAction(self.main_window.text('language_en'), self, checkable=True)
        self.language_en_action.triggered.connect(lambda: self.main_window.set_language('en'))
        self.language_action_group.addAction(self.language_en_action)
        self.language_menu.addAction(self.language_en_action)
        
        self.language_zh_action = QAction(self.main_window.text('language_zh_cn'), self, checkable=True)
        self.language_zh_action.triggered.connect(lambda: self.main_window.set_language('zh_CN'))
        self.language_action_group.addAction(self.language_zh_action)
        self.language_menu.addAction(self.language_zh_action)
        
        # Mode button
        self.mode_button = QPushButton(self.main_window.text('switch_to_read'))
        self.mode_button.setStyleSheet('''
            QPushButton {
                background-color: #1976d2;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 6px 12px;
                font-size: 12px;
                font-weight: 500;
            }
            QPushButton:hover {
                background-color: #1565c0;
            }
            QPushButton:pressed {
                background-color: #0d47a1;
            }
        ''')
        self.mode_button.clicked.connect(self.main_window.toggle_mode)
        self.setCornerWidget(self.mode_button, Qt.TopRightCorner)
    
    def open_file_dialog(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self.main_window,
            self.main_window.text('open_dialog_title'),
            '',
            self.main_window.text('markdown_filter'),
        )
        if file_path:
            self.main_window.open_file(file_path)
    
    def save_file_dialog(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self.main_window,
            self.main_window.text('save_dialog_title'),
            self.main_window.current_file_path or '',
            self.main_window.text('markdown_filter'),
        )
        if file_path:
            self.main_window.save_file(file_path)
    
    def update_mode_button(self):
        if self.main_window.is_edit_mode:
            self.mode_button.setText(self.main_window.text('switch_to_read'))
        else:
            self.mode_button.setText(self.main_window.text('switch_to_edit'))
    
    def apply_language(self):
        # Update menu titles
        self.file_menu.setTitle(self.main_window.text('file'))
        self.open_action.setText(self.main_window.text('open'))
        self.save_action.setText(self.main_window.text('save'))
        self.close_action.setText(self.main_window.text('close_app'))
        self.about_menu.setTitle(self.main_window.text('about'))
        self.version_action.setText(self.main_window.text('version'))
        self.language_menu.setTitle(self.main_window.text('language'))
        self.language_en_action.setText(self.main_window.text('language_en'))
        self.language_zh_action.setText(self.main_window.text('language_zh_cn'))
        
        # Update mode button
        self.update_mode_button()
        
        # Update language action check status
        self.language_en_action.setChecked(self.main_window.current_language == 'en')
        self.language_zh_action.setChecked(self.main_window.current_language == 'zh_CN')