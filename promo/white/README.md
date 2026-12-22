# Dragon Codex Boot · Glasswing 白色聊天界面版

30 秒横屏宣传片。聊天面板、输入框与选字演示使用白色背景。水印保留 18% 不透明度，调整了浅底上的轮廓对比度。画幅 1920 × 1080，每秒 48 帧，原始启动动画每秒 24 帧。原创配乐每分钟 120 拍。动画、手指点击、窗口出现、18% 不透明度和跨水印选中文字的演示都使用同一时间轴。片尾的双翼图案是为本片单独设计的视觉元素。

## 源码和素材

[下载 MP4](https://github.com/Microsiland/dragon-codex-boot/releases/download/glasswing-white-v1/Dragon-Codex-Boot-Glasswing-White.mp4) · [下载完整制作工程 ZIP](https://github.com/Microsiland/dragon-codex-boot/releases/download/glasswing-white-v1/Dragon-Codex-Boot-Glasswing-White-Project.zip)

本目录收录制作脚本。完整工程另含 inputs、plates、assets 和 evidence 等目录。请在解压后的工程中运行命令。若修改了此目录下的脚本，请先把修改过的文件拷贝到解压目录的同名位置。演示对话来自 layout.mjs 中的固定示例。

## 重建影片

解压后在项目目录运行。参考环境为 Windows 64 位、Python 3.9、FFmpeg 7.1 和 FFprobe。请保证 ffmpeg 和 ffprobe 在 PATH 中。

```powershell
python -m pip install -r requirements.txt
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\build-film.ps1
```

已包含文字图层和音乐，默认直接复用。要更改音乐，请编辑 score.py 并添加 -RebuildMusic。要修改文字与聊天界面，请编辑 layout.mjs，使用 Node.js 24 安装 playwright@1.58.1 并运行 npx playwright install chromium，再给构建脚本添加 -RebuildPlates。文字图层生成使用 Windows 的 Segoe UI 和微软雅黑字体。影片存放在 renders 目录。plan.py 管理音效时间点，film.py 管理镜头和合成。

## 画面与声音来源

- 采用本机项目的启动动画、前景序列和龙娘水印。原项目的媒体说明附在 inputs/MEDIA_NOTICE.md。这里交付的是本机制作工程，公开或商业使用前请确认原动画、角色及标志的授权。
- 真实聊天属于个人内容，画面采用离线重建的虚构专注计时器对话和演示光标。窗口接续依据 DragonCodexBoot.cs 的 LivePanel 与 PlaybackGate，放置比例和不透明度依据本机 Mark.cs。未附桌面录屏、账号或实际聊天。
- 音乐由 score.py 合成，已移除原视频音轨在成片中的声音。动作音效为归藏产品视频技能的程序合成音效，来源见 assets/sfx/SOURCE.md。mix_audio.py 和 check_delivery.py 来自 guizang-product-video-skill，按所附 GNU AGPL v3 许可使用。媒体素材的授权单独适用。

