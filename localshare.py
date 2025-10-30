import os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import unquote, quote

IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'}

class ResponsiveThumbnailHandler(SimpleHTTPRequestHandler):
    def list_directory(self, path):
        try:
            entries = os.listdir(path)
        except OSError:
            self.send_error(404, "No permission to list directory")
            return None

        entries.sort(key=lambda a: a.lower())

        displaypath = unquote(self.path)

        # Parent directory link (if root, goes to /)
        parent_path = os.path.dirname(displaypath.rstrip('/'))
        if parent_path == '':
            parent_path = '/'

        html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Directory listing for {displaypath}</title>
<style>
  /* Reset and base */
  * {{
    box-sizing: border-box;
  }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen,
      Ubuntu, Cantarell, "Open Sans", "Helvetica Neue", sans-serif;
    background: #fafafa;
    margin: 0; padding: 1rem 1rem 2rem;
    color: #202124;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
  }}
  h1 {{
    border-bottom: 3px solid #1a73e8;
    padding-bottom: 0.5rem;
    margin-bottom: 1rem;
    font-weight: 700;
    font-size: 1.5rem;
    word-break: break-word;
  }}
  a {{
    color: #1a73e8;
    text-decoration: none;
  }}
  a:hover, a:focus {{
    text-decoration: underline;
  }}
  .parent-link {{
    margin-bottom: 1rem;
    font-size: 1rem;
  }}

  /* Grid container */
  ul.file-list {{
    list-style: none;
    padding: 0;
    margin: 0;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
    gap: 1rem;
    flex-grow: 1;
  }}
  ul.file-list li {{
    background: white;
    border-radius: 8px;
    box-shadow: 0 1px 6px rgb(0 0 0 / 0.1);
    padding: 0.5rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    overflow-wrap: break-word;
    word-break: break-word;
  }}

  /* Folder icon styling */
  .folder-icon {{
    font-size: 3rem;
    margin-bottom: 0.4rem;
    user-select: none;
  }}

  /* Thumbnail styling */
  .thumbnail {{
    width: 100%;
    max-height: 110px;
    object-fit: contain;
    border-radius: 6px;
    box-shadow: 0 0 6px rgb(0 0 0 / 0.15);
    margin-bottom: 0.5rem;
    background: #f0f0f0;
  }}

  /* Filename styling */
  .filename {{
    font-size: 0.9rem;
    text-align: center;
    color: #202124;
    word-break: break-word;
  }}

  /* Footer */
  footer {{
    text-align: center;
    font-size: 0.8rem;
    color: #666;
    margin-top: 1rem;
    padding-top: 1rem;
    border-top: 1px solid #ddd;
  }}

  /* Responsive adjustments */
  @media (max-width: 480px) {{
    ul.file-list {{
      grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
      gap: 0.7rem;
    }}
    .folder-icon {{
      font-size: 2.5rem;
      margin-bottom: 0.3rem;
    }}
    .filename {{
      font-size: 0.85rem;
    }}
  }}
</style>
</head>
<body>
<h1>Directory listing for {displaypath}</h1>
<div class="parent-link"><a href="{quote(parent_path)}">⬅️ Parent directory</a></div>
<ul class="file-list">
'''

        for name in entries:
            fullname = os.path.join(path, name)
            display_name = name + "/" if os.path.isdir(fullname) else name
            href = quote(name) + ("/" if os.path.isdir(fullname) else "")
            is_folder = os.path.isdir(fullname)
            ext = os.path.splitext(name)[1].lower()

            if is_folder:
                # Folder: folder icon + clickable folder name
                html += f'''
<li>
  <div class="folder-icon" aria-label="Folder">📁</div>
  <a class="filename" href="{href}">{display_name}</a>
</li>'''
            elif ext in IMAGE_EXTENSIONS:
                # Image file: thumbnail inside link
                html += f'''
<li>
  <a href="{href}">
    <img class="thumbnail" src="{href}" alt="{display_name}" loading="lazy" />
    <div class="filename">{display_name}</div>
  </a>
</li>'''
            else:
                # Other file: file icon + clickable name
                html += f'''
<li>
  <div class="folder-icon" aria-label="File">📄</div>
  <a class="filename" href="{href}">{display_name}</a>
</li>'''

        html += '''
</ul>
<footer>
Serving with custom Python HTTP Server
</footer>
</body>
</html>'''

        encoded = html.encode('utf-8', 'surrogateescape')

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()

        return self.wfile.write(encoded)

if __name__ == "__main__":
    PORT = 8080
    server_address = ("", PORT)
    httpd = ThreadingHTTPServer(server_address, ResponsiveThumbnailHandler)
    print(f"Serving on http://localhost:{PORT} ...")
    httpd.serve_forever()
