# terminal_web.py
from flask import Flask, request, jsonify, render_template_string
from terminal_core import Terminal
import os
import shutil


def parse_nl_command(text):
    text = text.lower().strip()

    # Create folder
    if "create a folder called" in text:
        folder = text.split("create a folder called")[-1].strip()
        if not os.path.exists(folder):
            os.mkdir(folder)
            return f"Folder '{folder}' created."
        else:
            return f"Folder '{folder}' already exists."

    # Delete folder
    elif "delete folder" in text:
        folder = text.split("delete folder")[-1].strip()
        if os.path.exists(folder):
            shutil.rmtree(folder)
            return f"Folder '{folder}' deleted."
        else:
            return f"Folder '{folder}' does not exist."

    # Move file
    elif "move" in text and "to" in text:
        try:
            parts = text.split()
            src_index = parts.index("move") + 1
            to_index = parts.index("to")
            src_name = " ".join(parts[src_index:to_index])
            dest = " ".join(parts[to_index+1:])

            # Auto-create destination folder if it doesn't exist
            if not os.path.exists(dest):
                os.mkdir(dest)

            # Search for source file in current directory and subfolders
            import glob
            matches = glob.glob(f'**/{src_name}', recursive=True)
            if matches:
                src_path = matches[0]  # take first match
                shutil.move(src_path, dest)
                return f"Moved '{src_path}' to '{dest}'."
            else:
                return f"Source file '{src_name}' not found."
        except Exception as e:
            return f"Error: {e}"


    else:
        return "Could not interpret command."


app = Flask(__name__)
T = Terminal()

HTML = """
<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Python Terminal (sandbox)</title>
</head>
<body>
<h3>Python Command Terminal (Sandbox)</h3>
<div>
<input id="cmd" style="width:80%" placeholder="Type command like: ls, pwd, mkdir test" />
<button onclick="send()">Run</button>
<button onclick="clr()">Clear</button>
</div>
<pre id="out" style="background:#111;color:#eee;padding:10px;height:400px;overflow:auto"></pre>
<script>
async function send(){
    const cmd = document.getElementById('cmd').value;
    const res = await fetch('/command', {
        method:'POST',
        headers:{'Content-Type':'application/json'},
        body: JSON.stringify({cmd})
    });
    const data = await res.json();
    const out = document.getElementById('out');
    out.textContent += '> ' + cmd + '\\n' + data.output + '\\n\\n';
    out.scrollTop = out.scrollHeight;
}
function clr(){ document.getElementById('out').textContent=''; }
document.getElementById('cmd').addEventListener('keydown', (e)=>{ if(e.key==='Enter') send(); });
</script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/command', methods=['POST'])
def command():
    data = request.get_json() or {}
    cmd = data.get('cmd', '')

    # Try normal CLI command first
    out = T.handle(cmd)

    # If CLI doesn't understand, try NLP parser
    if out == "Command not found":
        out = parse_nl_command(cmd)

    return jsonify({'output': out})



if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)




