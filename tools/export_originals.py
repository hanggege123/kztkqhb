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
    # 原版单文件地图保留早期赛事文案；现行互动地图已改用稿件沿革中的赛制。
    html = html.replace(
        "白帆自由都市主办开路杯。第89天车手本人驾驶参赛，先完成赛道并过线者夺冠。第90天客运考核另算。外国军队不得进城，选手的战车凭封签进入比赛区。",
        "开路杯由自由都市举办。十九路先跑通跨国通车考核，再进入港区参加正赛。外国军队不得进城，选手的战车凭封签进入比赛区。",
    )
    html = html.replace(
        "抵达白帆港。武装障碍赛按参赛车驾驶舱过线顺序决胜，通车考核仍以班车前轮计时。陆野练了九年的获奖感言，头一句是自家修理厂的地址。",
        "抵达自由都市，交验八站路单后参加开路杯。终点钟只认班车的前轮。陆野练了九年的获奖感言，头一句是自家修理厂的地址。",
    )
    for name in manifest["images"]:
        uri = "data:image/png;base64," + base64.b64encode((MAPS / name).read_bytes()).decode("ascii")
        html = html.replace(name, uri)
    tmp = TARGET / (manifest["map_file"] + ".tmp")
    tmp.write_bytes(html.encode("utf-8"))
    publish(tmp, manifest["map_sha256"])


if __name__ == "__main__":
    main()
