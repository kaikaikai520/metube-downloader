# 🎵 刘德华专用音乐下载器

一个简单的 Web 服务，用于从 YouTube 等平台下载视频并转换为 FLAC 无损音频格式，自动上传到群晖 NAS 存储。

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-Web-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ 功能特性

- 🎬 **视频下载** - 支持 YouTube 等主流视频平台
- 🎵 **格式转换** - 自动转换为 FLAC 无损音频
- 💾 **NAS 上传** - 自动上传到群晖 NAS 存储
- 🌐 **Web 界面** - 简洁的网页操作界面
- 📱 **响应式设计** - 支持手机和电脑访问

## 🚀 快速开始

### 环境要求

- Python 3.8+
- yt-dlp
- ffmpeg
- 群晖 NAS（已开启 SMB 共享）

### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/kaikaikai520/metube-downloader.git
cd metube-downloader
```

2. **创建虚拟环境**
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **安装 yt-dlp 和 ffmpeg**
```bash
# Ubuntu/Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg

# 安装 yt-dlp
pip install yt-dlp
```

5. **配置 NAS 路径**
编辑 `app.py` 中的配置：
```python
NAS_MOUNT_PATH = "/mnt/nas/openclaw"  # 改成你的 NAS 挂载路径
```

6. **挂载 NAS（可选，如果使用 SMB 方式）**
```bash
# 群晖 NAS 挂载示例
sudo mount -t cifs //你的NASIP/openclaw /mnt/nas/openclaw -o username=你的用户名,password=你的密码
```

7. **运行服务**
```bash
python app.py
```

服务将在 `http://0.0.0.0:8080` 启动

### 使用 Docker 运行

```bash
docker build -t metube-downloader .
docker run -d -p 8080:8080 \
  -v /path/to/nas:/mnt/nas/openclaw \
  metube-downloader
```

## 📖 使用方法

1. 打开浏览器访问 `http://你的服务器IP:8080`
2. 粘贴视频链接（支持 YouTube 等平台）
3. 点击「下载」按钮
4. 等待下载完成，文件自动上传到 NAS

## 🔧 API 接口

| 接口 | 方法 | 说明 |
|------|------|------|
| `/` | GET | Web 界面 |
| `/api/download` | POST | 下载视频，传入 JSON `{"url": "视频链接"}` |
| `/api/status` | GET | 查看服务状态 |

### API 示例

```bash
# 下载视频
curl -X POST http://localhost:8080/api/download \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=xxxxx"}'
```

## 📁 项目结构

```
metube-downloader/
├── app.py              # Flask 主程序
├── templates/
│   └── index.html      # Web 界面模板
├── cookies.txt         # Cookie 文件（用于需要登录的视频）
├── requirements.txt    # Python 依赖
└── README.md          # 本文件
```

## ⚠️ 注意事项

1. **Cookie 配置**：部分视频需要登录后才能下载，请将浏览器 Cookie 导出到 `cookies.txt`
2. **NAS 空间**：确保 NAS 有足够存储空间
3. **下载超时**：默认超时时间为 600 秒（10分钟），大视频可能需要调整
4. **版权提醒**：请勿下载受版权保护的内容，本工具仅供个人学习使用

## 🛠️ 故障排除

### 下载失败
- 检查视频链接是否有效
- 确认 cookie 已正确配置
- 查看终端输出的错误信息

### NAS 上传失败
- 检查 NAS 是否正确挂载
- 确认挂载目录有写入权限

### 格式转换失败
- 确保 ffmpeg 已正确安装
- 检查系统 PATH 中是否有 ffmpeg

## 📝 License

MIT License

## 👤 Author

- GitHub: [@kaikaikai520](https://github.com/kaikaikai520)

## 🤝 欢迎 Star

如果这个项目对你有帮助，请给我一个 ⭐️
