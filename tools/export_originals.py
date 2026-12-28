"""从仓库的独立图片还原四个原始图包和单文件地图。只使用 Python 3 标准库。"""
import base64
from hashlib import sha256
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "exports"
MAPS = ROOT / "world" / "maps"


def publish(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"文件与原始版本不同，未覆盖已有文件。请检查 {path}")
    out = path.with_suffix("")
    path.replace(out)
    print("已核对", out.name)


def main():
    TARGET.mkdir(exist_ok=True)
    manifest = json.loads(Path(__file__).with_name("originals.json").read_text(encoding="utf-8"))
    for name, archive in manifest["archives"].items():
        tmp = TARGET / (name + ".tmp")
        with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_STORED) as output:
            for member, source, timestamp, attr in archive["members"]:
                info = zipfile.ZipInfo(member, tuple(timestamp))
                info.create_system = 3
                info.external_attr = attr
                output.writestr(info, (ROOT / source).read_bytes())
        publish(tmp, archive["sha256"])

    html = (MAPS / manifest["map_file"]).read_text(encoding="utf-8")
    html = re.sub(r"\n/\* LOCAL-ASSETS \*/.*?/\* END-LOCAL-ASSETS \*/", "", html, count=1, flags=re.S)
    for name in manifest["images"]:
        uri = "data:image/png;base64," + base64.b64encode((MAPS / name).read_bytes()).decode("ascii")
        html = html.replace(name, uri)
    tmp = TARGET / (manifest["map_file"] + ".tmp")
    tmp.write_bytes(html.encode("utf-8"))
    publish(tmp, manifest["map_sha256"])


if __name__ == "__main__":
    main()
