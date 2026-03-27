from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QSplitter,
                             QListWidget, QListWidgetItem, QTextBrowser,
                             QPushButton, QFrame, QLabel, QApplication)
from PyQt5.QtCore import Qt, QUrl
from ui.edit_mode import SCROLLBAR_STYLE

class ReadModeWidget(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.toc_visible = True
        self.toc_items = []
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(0)

        self.setStyleSheet('background-color: #f7f6f3;')

        self.splitter = QSplitter(Qt.Horizontal)
        self.splitter.setStyleSheet('''
            QSplitter { background-color: #f7f6f3; }
            QSplitter::handle { background-color: transparent; width: 1px; }
        ''')

        # TOC sidebar
        self.toc_container = QFrame()
        self.toc_container.setStyleSheet('''
            QFrame {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e8e5e0;
                margin-right: 4px;
            }
        ''')
        toc_container_layout = QVBoxLayout(self.toc_container)
        toc_container_layout.setContentsMargins(8, 8, 8, 8)
        toc_container_layout.setSpacing(4)

        toc_header_widget = QWidget()
        toc_header_widget.setStyleSheet('background: transparent; border: none;')
        toc_header_layout = QHBoxLayout(toc_header_widget)
        toc_header_layout.setContentsMargins(8, 4, 4, 4)

        self.toc_title_label = QLabel("Contents")
        self.toc_title_label.setStyleSheet('''
            QLabel {
                font-size: 12px; font-weight: 600; color: #9b9a97;
                text-transform: uppercase; letter-spacing: 1px;
                border: none; background: transparent;
            }
        ''')
        toc_header_layout.addWidget(self.toc_title_label)
        toc_header_layout.addStretch()

        self.toc_toggle_btn = QPushButton("◀")
        self.toc_toggle_btn.setFixedSize(28, 28)
        self.toc_toggle_btn.setStyleSheet('''
            QPushButton {
                background-color: transparent; border: none;
                border-radius: 6px; font-size: 11px; color: #9b9a97;
            }
            QPushButton:hover { background-color: #f1f0ed; color: #37352f; }
        ''')
        self.toc_toggle_btn.clicked.connect(self.toggle_toc)
        toc_header_layout.addWidget(self.toc_toggle_btn)

        toc_container_layout.addWidget(toc_header_widget)

        self.toc = QListWidget()
        self.toc.setStyleSheet('''
            QListWidget {
                background-color: transparent; border: none;
                padding: 0; outline: none;
            }
            QListWidget::item {
                padding: 5px 10px; border: none; border-radius: 6px;
                margin: 1px 4px; color: #37352f; font-size: 13px;
            }
            QListWidget::item:hover { background-color: #f1f0ed; }
            QListWidget::item:selected { background-color: #2eaadc20; color: #2eaadc; }
        ''' + SCROLLBAR_STYLE)
        self.toc.itemClicked.connect(self.jump_to_section)
        toc_container_layout.addWidget(self.toc)

        # Collapsed TOC button
        self.toc_expand_btn = QPushButton("▶")
        self.toc_expand_btn.setFixedWidth(32)
        self.toc_expand_btn.setStyleSheet('''
            QPushButton {
                background-color: #ffffff; border: 1px solid #e8e5e0;
                border-radius: 8px; font-size: 11px; color: #9b9a97; padding: 8px 0;
            }
            QPushButton:hover { background-color: #f1f0ed; color: #37352f; }
        ''')
        self.toc_expand_btn.clicked.connect(self.toggle_toc)
        self.toc_expand_btn.hide()

        # Preview container
        self.preview_container = QFrame()
        self.preview_container.setStyleSheet('''
            QFrame {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e8e5e0;
            }
        ''')
        preview_container_layout = QVBoxLayout(self.preview_container)
        preview_container_layout.setContentsMargins(4, 4, 4, 4)

        self.preview = QTextBrowser()
        self.preview.setOpenExternalLinks(False)
        self.preview.anchorClicked.connect(self._handle_link)
        self.preview.setStyleSheet('''
            QTextBrowser {
                background-color: #ffffff; border: none;
                border-radius: 10px; padding: 40px;
            }
        ''' + SCROLLBAR_STYLE)
        preview_container_layout.addWidget(self.preview)

        self.splitter.addWidget(self.toc_container)
        self.splitter.addWidget(self.preview_container)
        self.splitter.setSizes([220, 780])

        content_layout = QHBoxLayout()
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(4)
        content_layout.addWidget(self.toc_expand_btn)
        content_layout.addWidget(self.splitter)

        layout.addLayout(content_layout)

    def _handle_link(self, url):
        """Handle link clicks — copy:// for code copy, external links open in browser."""
        url_str = url.toString()
        if url_str.startswith('copy://'):
            block_id = url_str.replace('copy://', '')
            renderer = self.main_window.get_markdown_renderer()
            code_text = renderer.get_code_block(block_id)
            if code_text:
                clipboard = QApplication.clipboard()
                clipboard.setText(code_text)
        elif url_str.startswith('http://') or url_str.startswith('https://'):
            import webbrowser
            webbrowser.open(url_str)

    def set_preview_html(self, html):
        self.preview.setHtml(html)

    def update_toc(self):
        self.toc.clear()
        self.toc_items = []

        renderer = self.main_window.get_markdown_renderer()
        toc_entries = renderer.get_toc_entries()

        for entry in toc_entries:
            indent = '    ' * (entry['level'] - 1)
            item = QListWidgetItem(indent + entry['name'])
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
            self.toc_container.show()
            self.toc_expand_btn.hide()
            self.splitter.setSizes([220, 780])
        else:
            self.toc_container.hide()
            self.toc_expand_btn.show()
            self.splitter.setSizes([0, 1000])

    def apply_language(self):
        if self.main_window.current_language == 'zh_CN':
            self.toc_title_label.setText("目录")
        else:
            self.toc_title_label.setText("CONTENTS")
        self.update_toc()
