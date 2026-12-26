# 未央字体 · Weiyang Fonts

未央隶用在标题和菜单，未央书黑用在界面正文。两套字都配有基础拉丁字母和数字，适合中英文混排。

**首版是试制字库。** 未央隶收录 29 个汉字，未央书黑收录 112 个汉字。用于长文本时，请配置中文后备字体。

[下载首版字体包](https://github.com/dimlyai/weiyang-fonts/releases/download/v0.1.0/Weiyang-Fonts.zip) · [下载离线试字页](https://github.com/dimlyai/weiyang-fonts/releases/download/v0.1.0/index.html) · [查看发行记录](https://github.com/dimlyai/weiyang-fonts/releases)

![未央隶的山河万里与英文 Mountains and Rivers，下方是书黑正文和数字的界面示例](docs/specimen.png)

## 选字

| 字体 | 适用场景 | 桌面 | 网页 | 字符表 |
| --- | --- | --- | --- | --- |
| 未央隶 04 · 标题 | 大标题、章节名 | [TTF](fonts/WeiyangLiProof04-Title.ttf) | [WOFF2](fonts/WeiyangLiProof04-Title.woff2) | [96 个字符](fonts/li-charset.txt) |
| 未央隶 04 · 小字 | 菜单、卡片标题 | [TTF](fonts/WeiyangLiProof04-Text.ttf) | [WOFF2](fonts/WeiyangLiProof04-Text.woff2) | [96 个字符](fonts/li-charset.txt) |
| 未央书黑 11 · 衡 | 正文、时间、数值 | [TTF](fonts/WeiyangShuhei11-Heng.ttf) | [WOFF2](fonts/WeiyangShuhei11-Heng.woff2) | [224 个字符](fonts/charset.txt) |

未央隶的字形偏扁，燕尾只落在少数主笔上。未央书黑让短横稍提、底横放稳，钩画转弯处保留厚度。可以在试字页输入「山河万里」「三国天下」「武将体力 15/15」观察这些细节。

## 使用

解压后用浏览器打开 `index.html` 即可离线试排。切换字体会更新字符表。遇到未收录的字，页面会列出缺字并使用系统字体补齐。

桌面应用可安装 `fonts/` 里的 TTF。网页可使用 WOFF2，例如将下面的样式放在与 `fonts/` 同级的样式表中。

```css
@font-face {
  font-family: "Weiyang Shuhei";
  src: url("./fonts/WeiyangShuhei11-Heng.woff2") format("woff2");
  font-display: swap;
}

body {
  font-family: "Weiyang Shuhei", "PingFang SC", "Microsoft YaHei", sans-serif;
}
```

## 从源码构建

字形由 [li.py](sources/li.py) 与 [body.py](sources/body.py) 中的笔画和贝塞尔曲线生成。构建不需要另装底稿字体。以下命令在 Python 3.12 环境下验证过，建议在虚拟环境中运行。

```sh
python -m pip install -r requirements.txt
python sources/build.py --zip
```

构建脚本会生成字体和字符表，核对两种格式中的轮廓、字宽、字符映射和授权信息，再生成独立试字页。带上 `--zip` 会额外生成 `dist/Weiyang-Fonts.zip`。

欢迎通过 [Issues](https://github.com/dimlyai/weiyang-fonts/issues) 提交缺字或笔画反馈。请附上字体款式、要观察的字和使用字号。

## 许可

本项目的字体、字形源码、构建脚本和配套文档以 [SIL Open Font License 1.1](LICENSE) 发布，未指定保留字体名。可在商业作品中使用和嵌入字体。分发字体时请保留版权声明与许可证，字体文件本身不可单独出售。详见 [OFL 官方全文](https://openfontlicense.org/open-font-license-official-text/)。

## English

Weiyang is a Chinese type project with two clerical-script display cuts and a humanist sans for UI text. This first release covers 29 Han characters in Weiyang Li and 112 in Weiyang Shuhei, plus basic Latin letters, digits and selected punctuation. Set a fallback for other characters. Open `index.html` offline to try all three fonts and check coverage. The fonts and sources are available under the SIL Open Font License 1.1.
