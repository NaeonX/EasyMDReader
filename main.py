import sys
import os
import ctypes

# Hide console window for Windows
if os.name == 'nt':
    ctypes.windll.kernel32.SetConsoleTitleW('EasyMDReader')
    ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)

from PyQt5.QtWidgets import QApplication, QMainWindow, QTextEdit, QSplitter, QAction, QActionGroup, QFileDialog, QPushButton, QVBoxLayout, QWidget, QListWidget, QListWidgetItem, QStackedWidget, QTextBrowser
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QColor, QFont, QIcon, QPainter, QPixmap

APP_VERSION = 'v0.2.0'

UI_TEXT = {
    'en': {
        'window_title': 'EasyMDReader',
        'file': 'File',
        'open': 'Open',
        'save': 'Save',
        'close_app': 'Close Program',
        'switch_to_read': 'Switch to Read Mode',
        'switch_to_edit': 'Switch to Edit Mode',
        'mode_edit': 'Edit Mode',
        'mode_read': 'Read Mode',
        'untitled': 'Untitled',
        'about': 'About',
        'version': f'Version: {APP_VERSION}',
        'language': 'Language',
        'language_en': 'English',
        'language_zh_cn': '简体中文',
        'loading_preview': 'Loading preview...',
        'loading_engine': 'Loading Markdown engine...',
        'open_dialog_title': 'Open Markdown File',
        'save_dialog_title': 'Save Markdown File',
        'markdown_filter': 'Markdown Files (*.md);;All Files (*)',
        'splash_subtitle': 'Preparing the editor and Markdown preview...',
        'splash_starting': 'Starting EasyMDReader...',
        'splash_loading_ui': 'Loading interface...',
        'default_text': (
            '# Welcome to EasyMDReader\n\n'
            'This is a lightweight Markdown reader and editor.\n\n'
            '## Features\n'
            '- Markdown editing\n'
            '- Real-time preview\n'
            '- Syntax highlighting\n'
            '- File operations\n'
            '- Mode switching'
        ),
    },
    'zh_CN': {
        'window_title': 'EasyMDReader',
        'file': '文件',
        'open': '打开',
        'save': '保存',
        'close_app': '关闭程序',
        'switch_to_read': '切换到阅读模式',
        'switch_to_edit': '切换到编辑模式',
        'mode_edit': '编辑模式',
        'mode_read': '阅读模式',
        'untitled': '未命名',
        'about': '关于',
        'version': f'版本：{APP_VERSION}',
        'language': '语言切换',
        'language_en': 'English',
        'language_zh_cn': '简体中文',
        'loading_preview': '正在加载预览...',
        'loading_engine': '正在加载 Markdown 引擎...',
        'open_dialog_title': '打开 Markdown 文件',
        'save_dialog_title': '保存 Markdown 文件',
        'markdown_filter': 'Markdown 文件 (*.md);;所有文件 (*)',
        'splash_subtitle': '正在准备编辑器和 Markdown 预览...',
        'splash_starting': '正在启动 EasyMDReader...',
        'splash_loading_ui': '正在加载界面...',
        'default_text': (
            '# 欢迎使用 EasyMDReader\n\n'
            '这是一个轻量级 Markdown 阅读和编辑工具。\n\n'
            '## 功能特性\n'
            '- Markdown 编辑\n'
            '- 实时预览\n'
            '- 语法高亮\n'
            '- 文件打开与保存\n'
            '- 模式切换'
        ),
    },
}

class MarkdownReader(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_language = 'zh_CN'
        self.current_file_path = None
        self.is_edit_mode = True
        self.preview_delay_ms = 200
        self.markdown_module = None
        self.html_formatter_class = None
        self.markdown_css = ''
        self.renderer_ready = False
        self.open_action = None
        self.save_action = None
        self.close_action = None
        self.mode_button = None
        self.file_menu = None
        self.about_menu = None
        self.version_action = None
        self.language_menu = None
        self.language_action_group = None
        self.language_en_action = None
        self.language_zh_action = None
        self.preview_timer = QTimer(self)
        self.preview_timer.setSingleShot(True)
        self.preview_timer.timeout.connect(self.update_preview)
        self.default_text = self.text('default_text')
        self.init_ui()

    def text(self, key):
        return UI_TEXT[self.current_language][key]
    
    def init_ui(self):
        self.setWindowTitle(self.text('window_title'))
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

        self.create_menus()
        
        # Connect editor text change to preview update
        self.editor.textChanged.connect(self.schedule_preview_update)

        # Set initial mode to edit mode without blocking on a first render.
        self.switch_to_edit_mode()
        self.editor.setPlainText(self.default_text)
        loading_preview = self.build_status_html(self.text('loading_preview'))
        self.edit_preview.setHtml(loading_preview)
        self.read_preview.setHtml(loading_preview)
        self.apply_language()
        QTimer.singleShot(0, self.initialize_renderer)
    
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
    
    def create_menus(self):
        self.file_menu = self.menuBar().addMenu(self.text('file'))

        self.open_action = QAction(self.text('open'), self)
        self.open_action.triggered.connect(self.open_file)
        self.file_menu.addAction(self.open_action)

        self.save_action = QAction(self.text('save'), self)
        self.save_action.triggered.connect(self.save_file)
        self.file_menu.addAction(self.save_action)

        self.file_menu.addSeparator()

        self.close_action = QAction(self.text('close_app'), self)
        self.close_action.triggered.connect(self.close)
        self.file_menu.addAction(self.close_action)

        self.about_menu = self.menuBar().addMenu(self.text('about'))

        self.version_action = QAction(self.text('version'), self)
        self.version_action.setEnabled(False)
        self.about_menu.addAction(self.version_action)

        self.language_menu = self.about_menu.addMenu(self.text('language'))
        self.language_action_group = QActionGroup(self)
        self.language_action_group.setExclusive(True)

        self.language_en_action = QAction(self.text('language_en'), self, checkable=True)
        self.language_en_action.triggered.connect(lambda: self.set_language('en'))
        self.language_action_group.addAction(self.language_en_action)
        self.language_menu.addAction(self.language_en_action)

        self.language_zh_action = QAction(self.text('language_zh_cn'), self, checkable=True)
        self.language_zh_action.triggered.connect(lambda: self.set_language('zh_CN'))
        self.language_action_group.addAction(self.language_zh_action)
        self.language_menu.addAction(self.language_zh_action)

        self.mode_button = QPushButton(self.text('switch_to_read'))
        self.mode_button.clicked.connect(self.toggle_mode)
        self.mode_button.setFlat(True)
        self.menuBar().setCornerWidget(self.mode_button, Qt.TopRightCorner)

    def apply_language(self):
        self.default_text = self.text('default_text')

        if self.file_menu:
            self.file_menu.setTitle(self.text('file'))
        if self.open_action:
            self.open_action.setText(self.text('open'))
        if self.save_action:
            self.save_action.setText(self.text('save'))
        if self.close_action:
            self.close_action.setText(self.text('close_app'))
        if self.about_menu:
            self.about_menu.setTitle(self.text('about'))
        if self.version_action:
            self.version_action.setText(self.text('version'))
        if self.language_menu:
            self.language_menu.setTitle(self.text('language'))
        if self.language_en_action:
            self.language_en_action.setText(self.text('language_en'))
        if self.language_zh_action:
            self.language_zh_action.setText(self.text('language_zh_cn'))

        if self.mode_button:
            self.mode_button.setText(
                self.text('switch_to_read') if self.is_edit_mode else self.text('switch_to_edit')
            )

        if self.language_en_action:
            self.language_en_action.setChecked(self.current_language == 'en')
        if self.language_zh_action:
            self.language_zh_action.setChecked(self.current_language == 'zh_CN')

        if not self.renderer_ready:
            loading_preview = self.build_status_html(self.text('loading_preview'))
            self.edit_preview.setHtml(loading_preview)
            self.read_preview.setHtml(loading_preview)

        self.update_window_title()

    def set_language(self, language_code):
        if language_code == self.current_language:
            return

        self.current_language = language_code
        self.apply_language()
        self.update_preview()

    def build_status_html(self, message):
        return f'<html><body><p>{message}</p></body></html>'

    def update_window_title(self):
        file_name = (
            os.path.basename(self.current_file_path)
            if self.current_file_path else self.text('untitled')
        )
        mode_text = self.text('mode_edit') if self.is_edit_mode else self.text('mode_read')
        self.setWindowTitle(f"{self.text('window_title')}-{file_name}[{mode_text}]")
    
    def update_preview(self):
        if not self.renderer_ready:
            loading_html = self.build_status_html(self.text('loading_engine'))
            self.edit_preview.setHtml(loading_html)
            self.read_preview.setHtml(loading_html)
            return

        text = self.editor.toPlainText()
        html = self.render_markdown(text)
        self.edit_preview.setHtml(html)
        self.read_preview.setHtml(html)

        if not self.is_edit_mode:
            self.update_toc()

    def schedule_preview_update(self):
        if not self.renderer_ready:
            return

        self.preview_timer.start(self.preview_delay_ms)
    
    def toggle_mode(self):
        if self.is_edit_mode:
            self.switch_to_read_mode()
        else:
            self.switch_to_edit_mode()
    
    def switch_to_edit_mode(self):
        self.is_edit_mode = True
        self.mode_button.setText(self.text('switch_to_read'))
        self.mode_stack.setCurrentWidget(self.edit_page)
        self.update_window_title()
    
    def switch_to_read_mode(self):
        self.is_edit_mode = False
        self.mode_button.setText(self.text('switch_to_edit'))
        self.update_preview()
        self.mode_stack.setCurrentWidget(self.read_page)
        self.update_window_title()
    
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

    def initialize_renderer(self):
        self.ensure_markdown_engine()
        self.renderer_ready = True
        self.update_preview()

    def ensure_markdown_engine(self):
        if self.markdown_module and self.html_formatter_class:
            return

        import markdown as markdown_module
        from pygments.formatters import HtmlFormatter

        self.markdown_module = markdown_module
        self.html_formatter_class = HtmlFormatter
        self.markdown_css = HtmlFormatter().get_style_defs('.codehilite')

    def render_markdown(self, text):
        self.ensure_markdown_engine()
        renderer = self.markdown_module.Markdown(
            extensions=['fenced_code', 'codehilite', 'toc']
        )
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
        ''' + self.markdown_css + '''
    </style>
</head>
<body>
    ''' + html + '''
</body>
</html>'''
        
        return complete_html
    
    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            self.text('open_dialog_title'),
            '',
            self.text('markdown_filter'),
        )
        if file_path:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                self.editor.setPlainText(content)
            self.current_file_path = file_path
            self.update_window_title()
    
    def save_file(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            self.text('save_dialog_title'),
            self.current_file_path or '',
            self.text('markdown_filter'),
        )
        if file_path:
            content = self.editor.toPlainText()
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            self.current_file_path = file_path
            self.update_window_title()


def create_startup_splash(language_code):
    pixmap = QPixmap(520, 280)
    pixmap.fill(QColor('#f4f1ea'))

    painter = QPainter(pixmap)
    painter.fillRect(0, 0, 520, 280, QColor('#f4f1ea'))
    painter.fillRect(24, 24, 472, 232, QColor('#1f2a44'))
    painter.setPen(QColor('#f4f1ea'))

    title_font = QFont('Segoe UI', 22)
    title_font.setBold(True)
    painter.setFont(title_font)
    painter.drawText(48, 112, 'EasyMDReader')

    subtitle_font = QFont('Segoe UI', 10)
    painter.setFont(subtitle_font)
    painter.drawText(48, 152, UI_TEXT[language_code]['splash_subtitle'])
    painter.end()

    return pixmap

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), 'assets', 'app.ico')))
    splash = app.splashScreen() if hasattr(app, 'splashScreen') else None
    startup_language = 'zh_CN'
    splash_pixmap = create_startup_splash(startup_language)
    from PyQt5.QtWidgets import QSplashScreen
    splash = QSplashScreen(splash_pixmap)
    splash.setWindowFlag(Qt.WindowStaysOnTopHint, True)
    splash.showMessage(
        UI_TEXT[startup_language]['splash_starting'],
        Qt.AlignBottom | Qt.AlignHCenter,
        QColor('#f4f1ea'),
    )
    splash.show()
    app.processEvents()

    window = MarkdownReader()
    window.setWindowIcon(app.windowIcon())
    splash.showMessage(
        UI_TEXT[startup_language]['splash_loading_ui'],
        Qt.AlignBottom | Qt.AlignHCenter,
        QColor('#f4f1ea'),
    )
    app.processEvents()
    window.show()
    splash.finish(window)
    sys.exit(app.exec_())
