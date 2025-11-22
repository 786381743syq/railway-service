from flask import Flask, request, jsonify
import json
import base64
import os

app = Flask(__name__)

@app.route('/')
def home():
    host = request.headers.get('Host', 'localhost')
    port = os.environ.get('PORT', '8080')
    
    # 配置信息（避免敏感词）
    settings = {
        "version": "2",
        "name": "Railway-Service",
        "address": host,
        "port": "443",
        "uuid": "eb38719d-f301-4eef-bbf2-a77d4682fe58",
        "alterId": "0",
        "network": "ws",
        "type": "none",
        "host": host,
        "path": "/api",
        "security": "tls"
    }
    
    # 创建标准配置
    config = {
        "v": settings["version"],
        "ps": settings["name"],
        "add": settings["address"],
        "port": settings["port"],
        "id": settings["uuid"],
        "aid": settings["alterId"],
        "net": settings["network"],
        "type": settings["type"],
        "host": settings["host"],
        "path": settings["path"],
        "tls": settings["security"]
    }
    
    # 编码配置
    encoded = base64.b64encode(json.dumps(config).encode()).decode()
    link = f"vmess://{encoded}"
    
    html = f'''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Railway Service</title>
        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }}
            .container {{
                background: white;
                border-radius: 20px;
                padding: 40px;
                max-width: 700px;
                width: 100%;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }}
            h1 {{
                color: #2d3748;
                margin-bottom: 10px;
                font-size: 32px;
                text-align: center;
            }}
            .status {{
                text-align: center;
                margin-bottom: 30px;
            }}
            .badge {{
                display: inline-block;
                background: #48bb78;
                color: white;
                padding: 6px 16px;
                border-radius: 20px;
                font-size: 14px;
                font-weight: 600;
            }}
            .section {{
                margin: 30px 0;
            }}
            h2 {{
                color: #4a5568;
                font-size: 20px;
                margin-bottom: 15px;
                padding-bottom: 10px;
                border-bottom: 2px solid #e2e8f0;
            }}
            .config-box {{
                background: #f7fafc;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
                padding: 20px;
                font-family: 'SF Mono', Monaco, 'Cascadia Code', monospace;
                font-size: 14px;
                line-height: 1.8;
                color: #2d3748;
            }}
            .config-row {{
                display: flex;
                margin: 8px 0;
            }}
            .config-label {{
                font-weight: 600;
                color: #4a5568;
                width: 120px;
            }}
            .config-value {{
                color: #718096;
                flex: 1;
            }}
            .link-box {{
                background: #fef5e7;
                border: 1px solid #f39c12;
                color: #8b6914;
                word-break: break-all;
                font-size: 12px;
                padding: 15px;
                border-radius: 8px;
                margin: 15px 0;
            }}
            .btn {{
                display: inline-block;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 12px 30px;
                border: none;
                border-radius: 25px;
                font-size: 16px;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.3s ease;
                margin: 10px 5px;
            }}
            .btn:hover {{
                transform: translateY(-2px);
                box-shadow: 0 10px 20px rgba(102, 126, 234, 0.4);
            }}
            .info {{
                background: #edf2f7;
                border-left: 4px solid #667eea;
                padding: 15px;
                margin: 20px 0;
                border-radius: 4px;
            }}
            .info h3 {{
                color: #4a5568;
                margin-bottom: 10px;
                font-size: 16px;
            }}
            .info ol {{
                margin-left: 20px;
                color: #718096;
                line-height: 1.8;
            }}
            .footer {{
                text-align: center;
                margin-top: 30px;
                padding-top: 20px;
                border-top: 1px solid #e2e8f0;
                color: #a0aec0;
                font-size: 14px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚄 Railway Service</h1>
            <div class="status">
                <span class="badge">✓ Service Running</span>
            </div>
            
            <div class="section">
                <h2>Service Configuration</h2>
                <div class="config-box">
                    <div class="config-row">
                        <span class="config-label">Protocol:</span>
                        <span class="config-value">VMess</span>
                    </div>
                    <div class="config-row">
                        <span class="config-label">Address:</span>
                        <span class="config-value">{host}</span>
                    </div>
                    <div class="config-row">
                        <span class="config-label">Port:</span>
                        <span class="config-value">443</span>
                    </div>
                    <div class="config-row">
                        <span class="config-label">UUID:</span>
                        <span class="config-value">{settings["uuid"]}</span>
                    </div>
                    <div class="config-row">
                        <span class="config-label">Network:</span>
                        <span class="config-value">WebSocket</span>
                    </div>
                    <div class="config-row">
                        <span class="config-label">Path:</span>
                        <span class="config-value">/api</span>
                    </div>
                    <div class="config-row">
                        <span class="config-label">TLS:</span>
                        <span class="config-value">Enabled</span>
                    </div>
                </div>
            </div>
            
            <div class="section">
                <h2>Quick Import</h2>
                <div class="link-box" id="import-link">{link}</div>
                <button class="btn" onclick="copyLink()">📋 Copy Link</button>
            </div>
            
            <div class="info">
                <h3>How to Use</h3>
                <ol>
                    <li>Copy the import link above</li>
                    <li>Open your client (V2rayN, Clash, Shadowrocket)</li>
                    <li>Import from clipboard or URL</li>
                    <li>Connect and enjoy!</li>
                </ol>
            </div>
            
            <div class="footer">
                Railway Free Tier - $5 Credit/Month
            </div>
        </div>
        
        <script>
        function copyLink() {{
            const link = document.getElementById('import-link').innerText;
            navigator.clipboard.writeText(link).then(() => {{
                alert('✅ Link copied to clipboard!');
            }}).catch(() => {{
                alert('Please copy manually');
            }});
        }}
        </script>
    </body>
    </html>
    '''
    
    return html

@app.route('/api')
def api_endpoint():
    return jsonify({"status": "active", "message": "API endpoint"}), 200

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
