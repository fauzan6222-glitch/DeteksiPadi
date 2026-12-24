"""Uji antarmuka di subfolder seperti GitHub Pages tanpa mengunggah foto."""
import csv
import json
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
from threading import Thread

from PIL import Image
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "docs"


def gambar(format_foto, polos=False):
    im = Image.new("RGB", (200, 200), "white") if polos else Image.open(WEB / "contoh/2.jpg")
    with im, BytesIO() as data:
        im.save(data, format_foto)
        return dict(name="uji." + format_foto.lower(),
                    mimeType="image/" + format_foto.lower(), buffer=data.getvalue())


def periksa(page, url):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)
    page.set_default_timeout(8000)
    page.goto(url)
    el = page.locator
    info = json.loads((ROOT / "hasil/evaluasi.json").read_text(encoding="utf8"))
    with (ROOT / "hasil/prediksi.csv").open(encoding="utf8") as f:
        hasil = {r["file"]: r for r in csv.DictReader(f)}
    expect(el(".sample")).to_have_count(5)
    with page.expect_file_chooser() as chooser:
        el("#pilih").click()
    chooser.value.set_files(str(WEB / "contoh/4.jpg"))
    expect(el("#hasil")).to_be_visible()
    expect(el(".result b")).to_have_text(["Sehat","Sehat"])
    el("summary").click()
    expect(el("#isi table tr")).to_have_count(6)
    with page.expect_download() as dl:
        el("#unduh").click()
    data = json.loads(dl.value.path().read_text(encoding="utf8"))
    assert data["k"] == sum(data["suara"]) == 11
    assert len(data["fitur"]) == 29 and data["KNN"] == data["GaussianNB"] == "Sehat"
    el("#ulang").click()
    expect(el("#contoh")).to_be_visible()
    expect(el("#hasil")).to_be_hidden()
    for fmt in ("PNG","WEBP"):
        el("#file").set_input_files(gambar(fmt))
        expect(el("#hasil")).to_be_visible()
        el("#ulang").click()
    for i, nama in enumerate(info["contoh"]):
        el(".sample").nth(i).click()
        expect(el(".result b")).to_have_text([hasil[nama]["GaussianNB"], hasil[nama]["KNN"]])
        expect(el("#isi .ciri").first).to_be_visible()
        el("#ulang").click()
    for berkas, pesan in [
        (dict(name="uji.txt",mimeType="text/plain",buffer=b"teks"),"format foto"),
        (dict(name="besar.jpg",mimeType="image/jpeg",buffer=bytes(10485761)),"10 MB"),
        (gambar("PNG",True),"terlalu seragam"),
    ]:
        el("#file").set_input_files(berkas)
        expect(el("#catatan")).to_contain_text(pesan)
        expect(el("#hasil")).to_be_hidden()
    transfer = page.evaluate_handle("""async () => {
        const blob = await (await fetch('contoh/1.jpg')).blob()
        const d = new DataTransfer()
        d.items.add(new File([blob], 'blas.jpg', {type:'image/jpeg'}))
        return d
    }""")
    el("#drop").dispatch_event("drop", {"dataTransfer":transfer})
    expect(el("#catatan")).to_have_text("blas.jpg")
    expect(el(".result b")).to_have_text(["Blast","Blast"])
    assert "belum pasti" in page.evaluate("simpulan('Sehat','Blast')")
    for lebar in (390,1280):
        page.set_viewport_size({"width":lebar,"height":844})
        for menu in ("analisis","evaluasi","metode"):
            el(f'nav a[href="#{menu}"]').click()
            expect(el("#"+menu)).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth") <= lebar
    expect(el("#pustaka .ciri")).to_have_count(5)
    expect(el("#nilai table")).to_have_count(2)
    for i, model in enumerate(info["hasil"].values()):
        rows = el("#nilai table").nth(i).locator("tr")
        expect(rows).to_have_count(6)
        for j, row in enumerate(model["matriks"]):
            assert list(map(int,rows.nth(j+1).locator("td").all_text_contents())) == row
    assert not errors, errors
    print("U01–U25 lulus pada", page.context.browser.version)


if __name__ == "__main__":
    with TemporaryDirectory() as tmp, sync_playwright() as p:
        copytree(WEB, Path(tmp) / "DeteksiPadi")
        handler = partial(SimpleHTTPRequestHandler, directory=tmp)
        with ThreadingHTTPServer(("127.0.0.1",0), handler) as srv:
            Thread(target=srv.serve_forever,daemon=True).start()
            browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
            try:
                periksa(browser.new_page(), f"http://127.0.0.1:{srv.server_port}/DeteksiPadi/")
            finally:
                browser.close()
                srv.shutdown()
