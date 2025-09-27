#!/usr/bin/env python3
"""
Simple HTTP server for serving static HTML files.
Configured for Replit environment on port 5000.
"""

import http.server
import socketserver
import os
import sys
from pathlib import Path

# Configuration for Replit environment
HOST = "0.0.0.0"  # Required for Replit - must bind to all interfaces
PORT = 5000       # Required frontend port for Replit

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """
    Custom handler that adds cache control headers to prevent caching issues
    in Replit's iframe environment.
    """
    
    def end_headers(self):
        # Add cache control headers to prevent caching issues
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()
    
    def do_GET(self):
        """Handle GET requests with proper MIME types"""
        # Serve index.html for root path
        if self.path == '/':
            self.path = '/index.html'
        
        return super().do_GET()

def main():
    """Start the HTTP server"""
    # Change to the directory containing the static files
    web_dir = Path(__file__).parent
    os.chdir(web_dir)
    
    # Create the server
    with socketserver.TCPServer((HOST, PORT), CustomHTTPRequestHandler) as httpd:
        print(f"Serving Perfect Cut Beauty Salon website at http://{HOST}:{PORT}/")
        print(f"Directory: {web_dir}")
        print("Press Ctrl+C to stop the server")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
            sys.exit(0)

if __name__ == "__main__":
    main()