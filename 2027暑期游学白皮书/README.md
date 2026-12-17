# 2027 西班牙暑期游学白皮书

根据《西班牙夏令营》宣传册改写的 2027 年版白皮书：面向 12—18 岁中学生，萨拉曼卡十天九夜。重新排版，按 2026 年 12 月的官方资料核对了签证、入境和景点信息。

| 文件 | 说明 |
|---|---|
| `2027西班牙暑期游学白皮书.pdf` | 成品，A4 竖版 24 页，约 14 MB（也可以在 Releases 里下载） |
| `修改说明.md` | 改了什么、依据是什么、需要确认或补充的地方 |
| `source/index.html`、`source/style.css` | 排版源文件，每个 `<section class="page">` 是一页 |
| `source/assets/` | 用到的照片：4 张来自 Wikimedia Commons（见下方署名），其余来自原宣传册 |
| `tools/prepare_assets.py` | 从原宣传册抽出的图片和 4 张 Commons 原图生成 `source/assets/` |
| `tools/render.py` | 用 Chromium 把 HTML 导出 PDF，并检查有没有文字溢出、压到页脚 |

营期日期和价格还没定，白皮书里写的是“待公布”。

## 重新生成 PDF

```bash
pip install playwright pillow
playwright install chromium
python tools/render.py source/index.html out.pdf
```

输出 `{"issues": [], "pages": 24}` 表示 24 页都没有溢出。

字体用的是 macOS 自带的宋体（Songti SC）、苹方（PingFang SC）和 Baskerville，请在 Mac 上导出。

## 图片署名

以下 4 张来自 Wikimedia Commons，已按版面裁切：

| 仓库里的文件 | 原图 | 摄影 | 授权 |
|---|---|---|---|
| `source/assets/cover.jpg` | [Salamanca Capital - 131 (31407273045).jpg](https://commons.wikimedia.org/wiki/File:Salamanca_Capital_-_131_(31407273045).jpg) | Luis Rogelio HM | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| `source/assets/sal_facade.jpg` | [Portugal e Espanha DSC04626 (25943461962).jpg](https://commons.wikimedia.org/wiki/File:Portugal_e_Espanha_DSC04626_(25943461962).jpg) | Bernardo Baggio | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| `source/assets/sal_night.jpg` | [Salamanca, Puente Romano - 54013231433.jpg](https://commons.wikimedia.org/wiki/File:Salamanca,_Puente_Romano_-_54013231433.jpg) | liakada-web | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| `source/assets/avila.jpg` | [Avila with its 11th - 14th cent. walls (4) (29278899612).jpg](https://commons.wikimedia.org/wiki/File:Avila_with_its_11th_-_14th_cent._walls_(4)_(29278899612).jpg) | Richard Mortel | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |

`cover.jpg` 是 CC BY-SA 原图的裁切版，按同一协议（CC BY-SA 2.0）提供。PDF 封底印有同样的署名。

## 说明

- 原宣传册 PDF（约 42 MB）没有上传，只上传了从中裁切出来、白皮书用到的照片。
- 签证、入境政策核对到 2026 年 12 月。报名和递交签证前，请以西班牙及欧盟官方最新公布为准。
