# 西班牙留学项目书（精修版）

《西班牙留学项目书》的精修版：重新排版、重新裁切照片、按 2026 年 12 月的官方资料更正内容。

| 文件 | 说明 |
|---|---|
| `西班牙留学项目书（精修版）.pdf` | 成品，A4 竖版 27 页，约 15 MB（也可以在 Releases 里下载） |
| `修改说明.md` | 改了什么、依据是什么、需要确认的地方、待确认的高清替换照片 |
| `source/index.html`、`source/style.css` | 排版源文件，每个 `<section class="page">` 是一页 |
| `source/assets/` | 用到的照片，全部来自原版项目书，录取信上的学员姓名和激活码已打码 |
| `tools/prepare_assets.py` | 从原版 PDF 抽出的图片生成 `source/assets/`（裁切、打码） |
| `tools/render.py` | 用 Chromium 把 HTML 导出 PDF，并检查有没有文字溢出、压到页脚 |

## 重新生成 PDF

```bash
pip install playwright pillow
playwright install chromium
python tools/render.py source/index.html out.pdf
```

输出 `{"issues": [], "pages": 27}` 表示 27 页都没有溢出。

字体用的是 macOS 自带的宋体（Songti SC）、苹方（PingFang SC）和 Baskerville。在其他系统上导出会换成替代字体，版面可能变化，请在 Mac 上导出。

## 说明

- 原版 PDF 里有一位学员的完整姓名，没有上传到这个公开仓库。
- 政策、排名、收费信息核对到 2026 年 12 月。递交申请前，请以西班牙政府、各大学和签证中心最新公布为准。
