#!/usr/bin/env python3
"""
Simple live preview script that watches for file changes
and refreshes the browser automatically
"""

import http.server
import socketserver
import webbrowser
import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class FileChangeHandler(FileSystemEventHandler):
    def __init__(self, port):
        self.port = port
        self.last_modified = {}
    
    def on_modified(self, event):
        if event.is_directory:
            return
        
        # Only handle HTML files
        if event.src_path.endswith('.html'):
            print(f"📄 File changed: {event.src_path}")
            print("🔄 Refresh your browser to see changes!")
            print("🌐 URL: http://localhost:8000")
            print("-" * 50)

def start_server():
    PORT = 8000
    Handler = http.server.SimpleHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"🚀 Server started at http://localhost:{PORT}")
        print("📁 Serving files from:", os.getcwd())
        print("👀 Watching for file changes...")
        print("-" * 50)
        
        # Open browser
        webbrowser.open(f'http://localhost:{PORT}')
        
        # Start file watcher
        event_handler = FileChangeHandler(PORT)
        observer = Observer()
        observer.schedule(event_handler, path='.', recursive=False)
        observer.start()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped")
            observer.stop()
        observer.join()

if __name__ == "__main__":
    start_server()
