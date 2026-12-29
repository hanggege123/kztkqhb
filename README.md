# 开着坦克去看海

《十九路的夏天》是一个关于改装战车、结伴旅行和第一次看见大海的少年冒险故事。

灾后 201 年，陆野在红井镇的修理厂里翻出父亲的旧车架。父亲只准他护送十九路到七桥城。少年却把一张画了 4,700 公里的地图塞进驾驶舱，地图的另一头是白帆港。

![大麦号和十九路行驶在去白帆港的公路上](art/lookdev/08-盐风公路.png)

## 从这里开始

1. [序章补篇《出门以前》](story/序章-出门以前.md) 记录陆家修理厂、父亲当年的事故、送药考验和临行前的夜晚。
2. [第一部《十九路的夏天》](story/十九路的夏天.md) 收录八站主线、武装障碍赛、宿敌私章、沿途支线、谜底和后日谈。也可阅读 [PDF](story/开着坦克去看海-十九路的夏天-武装障碍赛版.pdf) 或下载 [Word 原稿](story/开着坦克去看海-十九路的夏天-武装障碍赛版.docx)。
3. [残海大陆编年史](world/chronicle/开着坦克去看海-残海大陆编年史.pdf) 从灾变前的车站写到少年出发的夏天。[互动年表](world/chronicle/开着坦克去看海-残海大陆编年史.html)可以按年代、阵营、主题检索。
4. [四种画风互动地图](world/maps/残海大陆-四种画风互动地图.html) 包含八方势力和十九路行程。可查看[四版对照](world/maps/残海大陆-四版画风对照.png)、[势力标注图](world/maps/八方势力图)与[无字底图](world/maps/无字底图)。

### 离线查看

在仓库首页选择 **Code → Download ZIP**，解压后用浏览器打开 `world/maps/残海大陆-四种画风互动地图.html`。地图直接读取同目录的四张无字底图和 `art/cities` 的八张城市图，请保留目录结构。互动年表可以单独下载打开。

### 还原原版单文件与压缩包

需要独立发送原版地图或图包时，在仓库根目录运行以下命令，仅需 Python 3 标准库。

```sh
python3 tools/export_originals.py
```

脚本在 `exports/` 下生成原版单文件互动地图，以及八人设定与大麦号、悬赏令、八城全景、四版势力图与无字底图四个 ZIP。每份导出都会与收录时的 SHA-256 校验值比对。原版地图保留早期赛事文案，可在「载入八城全景图」中直接选择导出的八城 ZIP。

## 十九路沿途八站

| 站名 | 累计里程 | 沿途人物与悬赏 |
| --- | ---: | --- |
| [红井镇](art/cities/01-红井镇.png) | 0 km | [陆野](art/characters/01-陆野.png)、[闻夏](art/characters/02-闻夏.png)、[铁胃](art/bounties/01-铁胃.png) |
| [七桥城](art/cities/02-七桥城.png) | 380 km | [陶小满](art/characters/05-陶小满.png)、[断桥蛾](art/bounties/02-断桥蛾.png) |
| [逐雨城](art/cities/03-逐雨城.png) | 920 km | [阿茹娜](art/characters/04-阿茹娜.png)、[钩爷](art/bounties/03-钩爷.png) |
| [百井自由市](art/cities/04-百井自由市.png) | 1,320 km | 干泳池速降、钻机事故 |
| [鸣钟城](art/cities/05-鸣钟城.png) | 2,090 km | [祝遥](art/characters/06-祝遥.png)、试炼所 |
| [苍鹿城](art/cities/06-苍鹿城.png) | 2,610 km | [罗骁](art/characters/03-罗骁.png)、九分钟休战 |
| [铅湾旧港](art/cities/07-铅湾旧港.png) | 4,160 km | [严冬](art/characters/07-严冬.png)、[沉城鲸](art/bounties/04-沉城鲸.png) |
| [白帆港](art/cities/08-白帆港.png) | 4,700 km | [费铎](art/characters/08-费铎.png)、开路杯与西堤 |

## 设计与美术

- [世界与斗气](design/世界与斗气.md) 收录八方势力、六系天赋与传承。
- [战斗与改装](design/战斗与改装.md) 记录越肩战斗、驾驶、机械指挥、部位破坏、回收和物流。
- [万象车架](design/万象车架.md) 记录从父亲的破车架到万象·零式的成长路线。
- [开路杯](design/开路杯.md) 收录武装障碍赛规则和五道检查门。
- 美术原图按[人物](art/characters)、[大麦号三形态](art/vehicles)、[公路悬赏令](art/bounties)、[城市](art/cities)、[风格探索与驾驶视角](art/lookdev)分类。
- [旷野之息风格人物设定](art/characters-botw) 是一组《塞尔达传说：旷野之息》启发的画风参考。原有[人物设定](art/characters)仍保留。其中[叶晴](art/characters-botw/09-叶晴.png)此前没有人设图，这张是按她高空气象测绘员的身份提出的设计稿。[陆川](art/characters-botw/10-陆川.png)与[林禾](art/characters-botw/11-林禾.png)也是提出的设计稿：设定没有描写他们的外貌，两人的名字仍是暂名。高清三视图在 [art/characters-botw/turnarounds](art/characters-botw/turnarounds)。

## 稿件沿革

当前版本从序章补篇接入武装障碍赛稿。大麦号沿用收割机驾驶舱和座椅，承力车架来自父亲。开路杯由车手本人驾驶，先完成赛道并过线者夺冠。次日的客运考核另算。以上两项更新优先于早期稿中的描述。设定、剧情与参数处于设计阶段。

[早期八卷架构和小说前三章](archive/early)、[初版剧情](archive/story-v1)与[大陷坑初版地图](archive/first-map)保留为历史参考。现行设定取四版地图的局部陷坑，范围仅在灰冠旧都车站附近的几个街区。
