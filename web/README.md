# 未央书黑 1.042 · Web 分片版

将解压后的 `weiyang/` 目录放在网站静态资源目录中。保持 CSS、`woff2/` 目录和 LICENSE 的相对位置不变。若使用 Git 仓库，可将 `web/` 复制为 `weiyang/`。

## 接入

在页面的 `<head>` 中引入一个样式表。示例假定网站根路径下有 `/weiyang/`。

```html
<link rel="stylesheet" href="/weiyang/weiyang.css">
<style>
  body, button, input, select, textarea {
    font-family: "Weiyang Shuhei", "PingFang SC", "Microsoft YaHei", sans-serif;
  }
  body { font-weight: 400; line-height: 1.65; }
</style>
```

如果原来引入了完整字体的 `fonts/weiyang.css` 或内联的同名 `@font-face`，请用分片样式表替换。保留已有的字号和行高即可。阅读款改用 `reading.css` 和 `"Weiyang Shuhei Reading"`。两个家族本版共用轮廓、排版数据和 WOFF2 文件。仅提供常规 400 字重。

## 加载方式

CSS 使用 `unicode-range` 和 `font-display: swap`，无需 JavaScript。英文、数字及标点共用基础片，常见界面用字集中在 UI 片，其他汉字按组加载。总计 35 片，覆盖 8,235 个汉字和 125 个其他字符。字库外的字符由系统字体补齐。

浏览器会为页面用到的字请求相应分片。不同页面可复用已缓存的分片。请勿预加载所有文件。文字类型很丰富的长页面可能请求很多分片，完整遍历字库时总传输量会高于单文件版。

## 部署和检查

- 同域静态托管可直接部署。使用 R2 或独立 CDN 域名时，请将链接改为对应的 CSS 绝对地址，为字体响应配置允许站点来源的跨域访问。若使用内容安全策略，请同时允许样式和字体的来源。
- CSS 的 Content-Type 为 `text/css`，建议开启 Brotli 或 gzip 压缩，并使用 `Cache-Control: no-cache` 以便更新。WOFF2 为 `font/woff2`，文件名含内容摘要，可用 `Cache-Control: public, max-age=31536000, immutable`。更新时先传字体再传 CSS，旧文件保留到缓存过期。
- 在浏览器开发者工具的网络面板筛选 Font。仅显示英文和数字时应只有 base 片。添加“首页 登录 搜索”后应补载 ui 片。添加“𠙶”时会再补载一个汉字分片。
- [构建源码与完整字体](https://github.com/dimlyai/weiyang-fonts) · [SIL Open Font License 1.1](LICENSE)
