from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QVBoxLayout, QHBoxLayout, QPushButton, QStackedWidget, QPlainTextEdit, QTextBrowser


class MarkdownEditor(QWidget):
    def __init__(self, file_path, parent=None):
        super().__init__(parent)

        self.file_path = file_path

        self.file_view_layout = QVBoxLayout()
        self.setLayout(self.file_view_layout)

        self.file_view_layout.setContentsMargins(0, 0, 0, 0)
        self.file_view_layout.setSpacing(0)

        mode_change = QWidget()
        mode_change_layout = QHBoxLayout()
        mode_change.setLayout(mode_change_layout)

        edit_button = QPushButton("Режим редактирования")
        view_button = QPushButton("Режим просмотра")

        mode_change_layout.addWidget(edit_button)
        mode_change_layout.addWidget(view_button)

        text = QStackedWidget()

        self.editor = QPlainTextEdit()
        self.editor.setReadOnly(False)
        self.editor.setPlainText(file_path.read_text(encoding="utf-8"))

        text_view_mode = QTextBrowser()
        text_view_mode.setMarkdown(self.editor.toPlainText())

        text.addWidget(text_view_mode)
        text.addWidget(self.editor)
        text.setCurrentWidget(self.editor)

        self.file_view_layout.addWidget(mode_change, 1)
        self.file_view_layout.addWidget(text, 24)

        edit_button.clicked.connect(lambda: text.setCurrentWidget(self.editor))
        view_button.clicked.connect(lambda: self._show_markdown_preview(self.editor, text_view_mode, text))

    def _show_markdown_preview(self, editor, viewer, text_widget):
        viewer.setMarkdown(editor.toPlainText())
        text_widget.setCurrentWidget(viewer)