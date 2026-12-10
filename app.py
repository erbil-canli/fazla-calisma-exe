import os
import sys
import webview


def resource_path(relative_path):
  base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
  return os.path.join(base_path, relative_path)


if __name__ == "__main__":
  html_file = resource_path("index.html")
  webview.create_window(
      "Fazla Çalışma Formu Otomasyonu",
      url=f"file:///{html_file.replace(os.sep, '/')}",
      width=1280,
      height=860,
  )
  webview.start()
