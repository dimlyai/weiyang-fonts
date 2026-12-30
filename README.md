# 未央字体 · Weiyang Fonts

未央隶用在标题和菜单，未央书黑用在界面正文。两套字都配有基础拉丁字母和数字，适合中英文混排。

**未央书黑 1.042** 收录 8,235 个汉字和 125 个其他编码字符。本版重绘了 72 个字，新增的 1,277 个汉字已合入主款和阅读款，仍在进行逐字审阅。未央隶 04 保持原样，收录 29 个汉字。

[下载 Web 分片包](https://github.com/dimlyai/weiyang-fonts/releases/download/v0.2.1/Weiyang-Shuhei-Web-1.042.zip) · [下载完整字体与源码](https://github.com/dimlyai/weiyang-fonts/releases/download/v0.2.0/Weiyang-Fonts.zip) · [下载离线试字页](https://github.com/dimlyai/weiyang-fonts/releases/download/v0.2.0/index.html) · [查看发行记录](https://github.com/dimlyai/weiyang-fonts/releases)

![未央隶的山河万里与英文 Mountains and Rivers，下方是书黑正文和数字的界面示例](docs/specimen.png)

## 选字

| 字体 | 适用场景 | 桌面 | 网页 | 字符表 |
| --- | --- | --- | --- | --- |
| 未央隶 04 · 标题 | 大标题、章节名 | [TTF](fonts/WeiyangLiProof04-Title.ttf) | [WOFF2](fonts/WeiyangLiProof04-Title.woff2) | [96 个字符](fonts/li-charset.txt) |
| 未央隶 04 · 小字 | 菜单、卡片标题 | [TTF](fonts/WeiyangLiProof04-Text.ttf) | [WOFF2](fonts/WeiyangLiProof04-Text.woff2) | [96 个字符](fonts/li-charset.txt) |
| 未央书黑 · 衡 | 正文、时间、数值 | [TTF](fonts/WeiyangShuhei-Heng.ttf) | [WOFF2](fonts/WeiyangShuhei-Heng.woff2) | [8,360 个字符](fonts/charset.txt) |
| 未央书黑 · 阅读 | 正文 | [TTF](fonts/WeiyangShuheiReading-Heng.ttf) | [WOFF2](fonts/WeiyangShuheiReading-Heng.woff2) | [8,360 个字符](fonts/charset.txt) |

未央书黑两款目前的轮廓和排版数据相同，家族名独立。网站选用其中一款即可。[上一版试制字体](https://github.com/dimlyai/weiyang-fonts/releases/tag/v0.1.0) 仍可下载。

未央隶的字形偏扁，燕尾只落在少数主笔上。未央书黑让短横稍提、底横放稳，钩画转弯处保留厚度。可以在试字页输入「山河万里」「三国天下」「武将体力 15/15」观察这些细节。

## 网页按需加载

[Web 分片包 v0.2.1](https://github.com/dimlyai/weiyang-fonts/releases/tag/v0.2.1) 沿用未央书黑 1.042 的字形。将解压后的 `weiyang/` 目录复制到静态资源目录，保留其中的 `woff2/` 目录。用以下代码替换原来引入完整字体的样式。

```html
<link rel="stylesheet" href="/weiyang/weiyang.css">
<style>
  body { font-family: "Weiyang Shuhei", "PingFang SC", "Microsoft YaHei", sans-serif; }
</style>
```

浏览器按显示的字符加载对应分片，无需 JavaScript。两个家族共用 35 片。阅读款请引入 `reading.css`，使用 `"Weiyang Shuhei Reading"`。详见[缓存、CDN 和跨域配置](web/README.md)。

| Chromium 冷启动样例 | 字体请求 | WOFF2 下载量 |
| --- | ---: | ---: |
| 完整主款 | 1 | 1,571 KiB |
| 分片版 · 英文与数字 | 1 | 8.5 KiB |
| 分片版 · 导航与账号界面 | 2 | 109 KiB |
| 分片版 · 短篇正文 | 3 | 163 KiB |

上表按[测试样文](sources/test_web.py)统计字体文件大小，不含 CSS 和 HTTP 头。每个 CSS 原始大小约 62 KiB，建议开启 Brotli 或 gzip 压缩。实际请求取决于页面用字。全字表会触发全部 35 片，合计约 1.83 MiB，展示整套字形时可使用单文件版。

## 完整字体与离线试排

解压后用浏览器打开 `index.html` 即可离线试排。切换字体会更新字符表。遇到未收录的字，页面会列出缺字并使用系统字体补齐。

桌面应用可安装 `fonts/` 里的 TTF。网页可直接引用 [weiyang.css](fonts/weiyang.css)，也可将下面的样式放在与 `fonts/` 同级的样式表中。

```css
@font-face {
  font-family: "Weiyang Shuhei";
  src: url("./fonts/WeiyangShuhei-Heng.woff2") format("woff2");
  font-display: swap;
}

body {
  font-family: "Weiyang Shuhei", "PingFang SC", "Microsoft YaHei", sans-serif;
}
```

## 从源码构建

[未央隶](sources/li.py) 用笔画和贝塞尔曲线生成字形。[未央书黑](sources/shuhei/build.py) 使用压缩的 TTX 母版和可编辑的分笔数据。构建不需要另装底稿字体。

- `sources/shuhei/base.ttx.gz` 保存基础轮廓、字宽和排版信息。重绘的 72 个字在母版中留空，按 [字表](sources/shuhei/selection.txt) 分四批绘制。各批脚本和 `position.py` 记录笔位及光学校正，详见[逐字设计说明](sources/shuhei/设计说明.csv)。
- `sources/shuhei/additions.json` 按字保存 1,277 个新增字的笔画名称和闭合路径。绘图坐标为 1000 UPM，向下为正，基线为 870。构建时合并笔画，翻转纵轴，以 0.45 单位的容差转换为 TrueType 二次曲线，再写入字符映射。

以下命令在 Python 3.12 环境下验证过，建议在虚拟环境中运行。

```sh
python -m pip install -r requirements.txt
python sources/build.py --zip
```

构建脚本会生成字体和字符表，核对两种格式中的轮廓、字宽、字符映射和授权信息，再生成独立试字页。带上 `--zip` 会额外生成 `dist/Weiyang-Fonts.zip`。

### 单独构建 Web 分片

在仓库根目录运行 `python sources/web.py`，可从现有 TTF 重建 `web/` 和 `dist/Weiyang-Shuhei-Web-1.042.zip`。脚本验证两款的字形和排版数据相同，检查各分片的轮廓、字宽、授权信息与 CSS 编码范围。构建时无需联网。

[分片字表](sources/web-sets.txt) 每行对应一组汉字。前两组优先覆盖网站导航、表单等界面用语和常用正文。其余分组参考 [jieba 0.42.1](https://pypi.org/project/jieba/0.42.1/) 词典中各词的频次，按词内用字累计后分组，组内按 Unicode 排序。英文、数字和标点自动归入基础片。若为某个站点调整分组，请确保每个汉字只出现一次。

可选浏览器测试需要 Playwright 和 Chromium。安装后运行 `python sources/test_web.py`，即可验证压缩包的动态加载、字符覆盖及分片与完整字体的渲染一致性。

欢迎通过 [Issues](https://github.com/dimlyai/weiyang-fonts/issues) 提交缺字或笔画反馈。请附上字体款式、要观察的字和使用字号。

## 许可

本项目的字体、字形源码、构建脚本和配套文档以 [SIL Open Font License 1.1](LICENSE) 发布，未指定保留字体名。可在商业作品中使用和嵌入字体。分发字体时请保留版权声明与许可证，字体文件本身不可单独出售。详见 [OFL 官方全文](https://openfontlicense.org/open-font-license-official-text/)。

## English

Weiyang Shuhei 1.042 covers 8,235 Han characters and 125 other code points. Its two family names currently share the same outlines and metrics. The 1,277 newly added characters are available in both families, with individual design reviews still in progress. Weiyang Li retains its two display cuts with 29 Han characters. Open `index.html` offline to try all four fonts and check coverage. Fonts and sources are available under the SIL Open Font License 1.1.
