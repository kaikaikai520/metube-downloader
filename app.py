#!/usr/bin/env python3
"""
Metube 下载转FLAC并上传NAS服务
使用 yt-dlp 直接下载，smb mount 方式上传
"""

import os
import subprocess
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# 群晖NAS挂载路径
NAS_MOUNT_PATH = "/mnt/nas/openclaw"

# 本地下载目录
DOWNLOAD_DIR = "/tmp/metube-downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)
os.makedirs(NAS_MOUNT_PATH, exist_ok=True)


def download_with_yt_dlp(url):
    """使用 yt-dlp 下载视频并转FLAC"""
    # 清理目录中的旧文件
    for f in os.listdir(DOWNLOAD_DIR):
        if f.endswith('.flac'):
            os.remove(os.path.join(DOWNLOAD_DIR, f))
    
    # 下载命令
    cmd = [
        'yt-dlp',
        '-x',  # 提取音频
        '--audio-format', 'flac',
        '--audio-quality', '0',
        '-o', f'{DOWNLOAD_DIR}/%(title)s.%(ext)s',
        url
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        if result.returncode != 0:
            return False, result.stderr
        return True, result.stdout
    except subprocess.TimeoutExpired:
        return False, "下载超时"
    except Exception as e:
        return False, str(e)


def get_latest_flac_file():
    """获取最新的FLAC文件"""
    try:
        files = os.listdir(DOWNLOAD_DIR)
        flac_files = [f for f in files if f.endswith('.flac')]
        if flac_files:
            flac_files.sort(key=lambda x: os.path.getmtime(os.path.join(DOWNLOAD_DIR, x)), reverse=True)
            return os.path.join(DOWNLOAD_DIR, flac_files[0])
    except Exception as e:
        print(f"获取文件失败: {e}")
    return None


def upload_to_nas(local_file):
    """上传文件到群晖NAS（通过挂载目录）"""
    if not local_file or not os.path.exists(local_file):
        return False, "文件不存在"
    
    filename = os.path.basename(local_file)
    dest_path = os.path.join(NAS_MOUNT_PATH, filename)
    
    try:
        # 复制文件到挂载目录
        import shutil
        shutil.copy2(local_file, dest_path)
        return True, filename
    except Exception as e:
        return False, str(e)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/download', methods=['POST'])
def download():
    data = request.get_json()
    url = data.get('url', '').strip()
    
    if not url:
        return jsonify({"success": False, "error": "请输入视频链接"})
    
    # 下载视频
    success, msg = download_with_yt_dlp(url)
    if not success:
        return jsonify({"success": False, "error": f"下载失败: {msg}"})
    
    # 获取下载的文件
    local_file = get_latest_flac_file()
    if not local_file:
        return jsonify({"success": False, "error": "未找到下载的音频文件"})
    
    # 上传到NAS
    success, msg = upload_to_nas(local_file)
    if not success:
        return jsonify({"success": False, "error": f"上传失败: {msg}"})
    
    return jsonify({
        "success": True, 
        "message": f"下载完成，已上传到NAS: {msg}"
    })


@app.route('/api/status')
def status():
    return jsonify({"success": True, "message": "服务正常"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
