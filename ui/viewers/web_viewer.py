from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebEngineCore import QWebEngineSettings
from PySide6.QtCore import QUrl

class WebViewer(QWebEngineView):
    def __init__(self, file_path, parent=None):
        super().__init__(parent)
        settings = self.settings()

        settings.setAttribute(
            QWebEngineSettings.WebAttribute.PluginsEnabled,
            True
        )

        settings.setAttribute(
            QWebEngineSettings.WebAttribute.PdfViewerEnabled,
            True,
        )

        self.load(QUrl.fromLocalFile(str(file_path)))