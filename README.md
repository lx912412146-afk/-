# 西班牙留学资料

| 内容 | 位置 |
|---|---|
| 西班牙留学项目书（精修版） | 本页下方，文件在仓库根目录 |
| 2027 西班牙暑期游学白皮书 | [`2027暑期游学白皮书/`](2027暑期游学白皮书/) |

## 西班牙留学项目书（精修版）

《西班牙留学项目书》的精修版：重新排版、重新裁切照片、按 2026 年 12 月的官方资料更正内容。

| 文件 | 说明 |
|---|---|
| `西班牙留学项目书（精修版）.pdf` | 成品，A4 竖版 27 页，约 17 MB（也可以在 Releases 里下载） |
| `修改说明.md` | 改了什么、依据是什么、需要确认的地方、待确认的高清替换照片 |
| `source/index.html`、`source/style.css` | 排版源文件，每个 `<section class="page">` 是一页 |
| `source/assets/` | 用到的照片：4 张来自 Wikimedia Commons（见下方署名），其余来自原版项目书；录取信上的学员姓名和激活码已打码 |
| `tools/prepare_assets.py` | 从原版 PDF 抽出的图片和 4 张 Commons 原图生成 `source/assets/`（裁切、打码） |
| `tools/render.py` | 用 Chromium 把 HTML 导出 PDF，并检查有没有文字溢出、压到页脚 |

### 重新生成 PDF

```bash
pip install playwright pillow
playwright install chromium
python tools/render.py source/index.html out.pdf
```

输出 `{"issues": [], "pages": 27}` 表示 27 页都没有溢出。

字体用的是 macOS 自带的宋体（Songti SC）、苹方（PingFang SC）和 Baskerville。在其他系统上导出会换成替代字体，版面可能变化，请在 Mac 上导出。

### 图片署名

以下 4 张来自 Wikimedia Commons，已按版面裁切：

| 仓库里的文件 | 原图 | 摄影 | 授权 |
|---|---|---|---|
| `source/assets/cover.jpg` | [Salamanca, Puente Romano - 54013231433.jpg](https://commons.wikimedia.org/wiki/File:Salamanca,_Puente_Romano_-_54013231433.jpg) | liakada-web | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| `source/assets/sal_plaza.jpg` | [Salamanca Capital - 131 (31407273045).jpg](https://commons.wikimedia.org/wiki/File:Salamanca_Capital_-_131_(31407273045).jpg) | Luis Rogelio HM | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| `source/assets/sal_facade.jpg` | [Portugal e Espanha DSC04626 (25943461962).jpg](https://commons.wikimedia.org/wiki/File:Portugal_e_Espanha_DSC04626_(25943461962).jpg) | Bernardo Baggio | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| `source/assets/sevilla.jpg` | [Plaza de España (Sevilla) - 01.jpg](https://commons.wikimedia.org/wiki/File:Plaza_de_Espa%C3%B1a_(Sevilla)_-_01.jpg) | Carlos Delgado | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |

`sal_plaza.jpg` 和 `sevilla.jpg` 是 CC BY-SA 原图的裁切版，按同一协议（CC BY-SA 2.0 / 4.0）提供。PDF 封底印有同样的署名。

### 说明

- 原版 PDF 里有一位学员的完整姓名，没有上传到这个公开仓库。
- 政策、排名、收费信息核对到 2026 年 12 月。递交申请前，请以西班牙政府、各大学和签证中心最新公布为准。
