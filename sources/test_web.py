"""Optional Chromium smoke test. Run after web.py with Playwright and Chromium installed."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from zipfile import ZipFile

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "dist/Weiyang-Shuhei-Web-1.042.zip"
UI = "首页 产品 解决方案 价格 文档 关于我们 登录 注册 欢迎回来，查看我的消息、更新个人资料。搜索 设置 取消 保存修改 2026"
TEXT = "在手机上阅读文章时，你可以根据自己的习惯调整字体大小和行距。系统会自动保存设置，下次打开页面时继续使用。"


def test_web():
    with ZipFile(PACKAGE) as z:
        files = {"/" + key: z.read(key) for key in z.namelist()}
    hits = []
    for name in ("weiyang.css", "WeiyangShuhei-Heng.woff2"):
        files["/full/" + name] = (ROOT / "fonts" / name).read_bytes()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            if self.path == "/":
                data = b'<!doctype html><meta charset=utf-8><link rel=icon href="data:,"><body></body>'
                mime = "text/html"
            elif self.path in files:
                data = files[self.path]
                mime = "text/css" if self.path.endswith(".css") else "font/woff2"
                if mime == "font/woff2":
                    hits.append(self.path)
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "max-age=3600")
            self.end_headers()
            self.wfile.write(data)

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server, sync_playwright() as p:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = p.chromium.launch()

        def page_for(css):
            page = browser.new_page(viewport={"width": 390, "height": 840})
            page.goto(f"http://127.0.0.1:{server.server_port}/")
            page.add_style_tag(url=css)
            family = "Weiyang Shuhei Reading" if "reading" in css else "Weiyang Shuhei"
            page.evaluate("""family => {
                document.body.style.font = '18px/1.6 "' + family + '"';
                document.body.style.fontFeatureSettings = '"kern", "palt", "ss01", "calt"';
            }""", family)
            hits.clear()
            return page

        def render(page, text):
            start = len(hits)
            page.evaluate("""async text => {
                document.body.textContent = text;
                document.body.getBoundingClientRect();
                await document.fonts.ready;
                if ([...document.fonts].some(f => f.status === 'error')) throw Error('Font decode failed');
            }""", text)
            new = hits[start:]
            print(len(new), sum(len(files[k]) for k in new), [k.split("/")[-1].split(".")[0] for k in new])
            return new

        for css in ("/weiyang/weiyang.css", "/weiyang/reading.css"):
            page = page_for(css)
            assert len(render(page, "ABC 10:30")) == 1 and "/base." in hits[0]
            assert len(render(page, "首页 登录 搜索")) == 1 and "/ui." in hits[-1]
            assert not render(page, UI)
            assert len(render(page, UI + "𠙶")) == 1 and "/han-34." in hits[-1]
            assert not render(page, "𠙶 首页 10:30")
            render(page, (ROOT / "fonts/charset.txt").read_text("utf8"))
            assert len(hits) == len(set(hits)) == 35
            page.close()

        for text in (UI, TEXT, "天气很好，山河万里。AV 10:30 Il1 1-7 𠙶"):
            original = page_for("/full/weiyang.css")
            assert len(render(original, text)) == 1
            page = page_for("/weiyang/weiyang.css")
            loaded = render(page, text)
            if text == UI:
                assert len(loaded) == 2
            assert sum(len(files[k]) for k in loaded) < len(files["/full/WeiyangShuhei-Heng.woff2"])
            assert original.screenshot() == page.screenshot(), text
            original.close()
            page.close()
        browser.close()
        server.shutdown()


if __name__ == "__main__":
    test_web()
