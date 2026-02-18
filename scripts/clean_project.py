import os
import re
import sys

EXTENSIONS = {'.py', '.html', '.css', '.js', '.txt'}
# Skip venv and git and media
EXCLUDE_DIRS = {'venv', '.git', '__pycache__', 'media', '.idea', '.vscode', 'node_modules', '.gemini'}
BASE_DIR = os.getcwd()

def remove_python_comments(text):
    pattern = r'(\"\"\"[\s\S]*?\"\"\"|\'\'\'[\s\S]*?\'\'\'|"(?:\\.|[^"\\])*"|\'(?:\\.|[^"\\])*\')|(#.*)'
    def replace(match):
        if match.group(1): return match.group(1)
        else: return ""
    return re.sub(pattern, replace, text)

def remove_html_comments(text):
    return re.sub(r'<!--[\s\S]*?-->', '', text)

def remove_css_js_comments(text):
    text = re.sub(r'/\*[\s\S]*?\*/', '', text)
    pattern = r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^"\\])*\')|(//.*)'
    def replace(match):
        if match.group(1): return match.group(1) # Keep strings
        else: return "" # Remove comments
    return re.sub(pattern, replace, text)

def process_file(filepath):
    _, ext = os.path.splitext(filepath)
    if ext not in EXTENSIONS:
        return

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading {filepath}: {e}", flush=True)
        return

    original_content = content
    
    if ext == '.py':
        content = remove_python_comments(content)
    elif ext == '.html':
        content = remove_html_comments(content)
    elif ext in {'.css', '.js'}:
        content = remove_css_js_comments(content)

    lines = content.splitlines()
    cleaned_lines = []
    for line in lines:
        if line.strip():
            cleaned_lines.append(line)
    
    new_content = '\n'.join(cleaned_lines)
    if new_content and not new_content.endswith('\n'):
        new_content += '\n'

    if new_content != original_content:
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Cleaned {filepath}", flush=True)
        except Exception as e:
            print(f"Error writing {filepath}: {e}", flush=True)

def main():
    print(f"Starting cleanup in {BASE_DIR}", flush=True)
    count = 0
    for root, dirs, files in os.walk(BASE_DIR):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for file in files:
            process_file(os.path.join(root, file))
            count += 1
    print(f"Cleanup complete. Processed {count} files.", flush=True)

if __name__ == "__main__":
    main()
