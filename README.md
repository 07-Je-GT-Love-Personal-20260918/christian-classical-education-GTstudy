# 基督教古典教育 · 自由教育传统 · GTstudy

当前发布标识：**classical-education-20261201-v11-GTstudy**（2026-12-01，Asia/Taipei）。

## 公开地址

- GitHub Pages：https://07-je-gt-love-personal-20260918.github.io/christian-classical-education-GTstudy/
- Surge：https://classical-education-20261201-v11-gtstudy.surge.sh/
- Vercel：https://classical-education-20261201-v11-gtstudy.vercel.app/
- 源码：https://github.com/07-Je-GT-Love-Personal-20260918/christian-classical-education-GTstudy

DNS 域名统一小写 gtstudy。沿用原仓库 ID 1415369239，仅重命名，不创建替代仓库。

## v11 编辑重构

- 首页以“学习怎样成为智慧”为主问题，采用五章阅读路线和一个课堂案例。深读依次处理教育目的、全书框架、历史传统、课堂检验与原典书目。旧版章节锚点转入深读页，原书目录、附录和延伸书目按需展开。
- 重写教育本质与圣约教导两节。用同一份学生作品区分观察、判断与责任，连接救赎故事和学校实践。认信分析附所依据的要理问答、信条和经文入口。
- 重做轻色、深色、版式、图标、目录及章节跳转。深读页保留 23 节、22 组五模式记忆地图、六地历史地图、六份 CCI 原典、和合本修订版 2010 经文卡与六种笔记标记。
- 首页独立为轻量静态页面，延后全文和书目搜索索引，使用原生文档滚动和 CSS 滚动进度，地图、短片继续按需加载。
- 构建将主页、深读、三份信经清洁版和联合信条原典库共六页同步生成到 `public/` 和 `docs/`。

## v10 恢复点

[v10-snapshot-20261201-before-v11-GTstudy](https://github.com/07-Je-GT-Love-Personal-20260918/christian-classical-education-GTstudy/releases/tag/v10-snapshot-20261201-before-v11-GTstudy) 固定在 `a22cd4896c35803723ffbbda306599913bf6840b`。旧镜像为 [Surge v10](https://classical-education-20261201-v10-gtstudy.surge.sh/) 和 [Vercel v10](https://classical-education-20261201-v10-gtstudy.vercel.app/)。

## v10 更新

- 23 个学习区段，22 组可展开的图标记忆地图。图标卡、关系链、分支图、对照表和主动回忆可原位切换。
- 六地地图支持点击地理标点，并按年代与制度、语言与社会、中文课堂三个角度查看。新增课堂证据工作坊、四幕视频、字幕及文字稿。
- 三份清洁版信经与三项联合信条原典库。文字、标点和脚注采用同组织 [three-creeds-GTstudy](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/tree/c263eba5b23fbb4ede3714a8e5d272cf31eaf24f) 已校对的 CCI 2015 中文版。用户此前确认公开使用许可；公开发布不改变译文版权。构建核对六份原典的 232 个单元和两组 SHA-256。释义、回忆题及编校说明放在正文之后。
- 全站经文卡支持同节、连续节、跨章、整章及连续引文。沿用 v9 已内置的简体上帝版摘录。其余引用在卡内按需加载信望爱承载的《和合本修订版 2010》繁体上帝版，并保留来源入口。在线内容受网络可用性影响。
- 目录默认二级，可逐级展开，本页内原生跳转。右下角工具一列排列，支持历史导航、顶部、底部、首页、目录和笔记。保留 v9 笔记导入导出，并按原段文字恢复位置。
- 记忆图按展开生成。首页只请求首屏文档，地图和视频按需加载，过渡集中在局部，并尊重系统减少动态效果的设定。

## v9 恢复点

[v9-snapshot-20261201-before-v10-GTstudy](https://github.com/07-Je-GT-Love-Personal-20260918/christian-classical-education-GTstudy/releases/tag/v9-snapshot-20261201-before-v10-GTstudy) 固定在 `58b13350a0f30e6ff98d4c1c13de98cc518e77ce`。该提交是本次升级前远端 main 的实际状态。旧镜像为 [Surge v9](https://classical-education-20261130-v9-gtstudy.surge.sh/) 和 [Vercel v9](https://classical-education-20261130-v9-gtstudy.vercel.app/)。

## v9 更新

- 21个学习区段：新增历史文化读图、1559/1563/1618—1619问题时间线、学习证据量表、每周四问复盘。
- 原创花园四幕情景动画：观察、技艺、判断、责任；手动切换或主动播放，后台暂停，不下载视频。
- 全页经文引用按钮：短段使用RCUVSS简体上帝版（和合本修订版2010），共40节；罗8:20—21沿用来源的合并显示。再次点击、外部点击、Esc和页面滚动关闭。整章引用提供同译本章节入口，不在弹窗复制整章。
- 经文随HTML保存，查看短段无需联网；保存来源链接及香港圣经公会版权声明。有限引用条款参香港圣经公会《活学圣经》版权页（Biblia公开预览）；未收录整卷。
- 修正年代“约5—6世纪”与“约1120年代”误识别；按文档可用宽度限制弹窗边界。
- 保留五种地图入口、离线地图、目录拖宽与折叠、页眉隐藏、六种笔记标记和JSON备份。
- 性能：新增交互无框架、无第三方脚本；事件委托，短过渡，主动播放，减少动态支持。没有声称达到所有设备上的固定帧率。
- 信经仍为CCI官方原文入口、原创比较及背诵提纲；未取得现代中文译文全文转载许可，未提供本站全文复制版。书目仍为31项精选，不声称穷尽全部出版物。

## v8 更新

- 增加历史问题时间线、文化情景卡、课堂检验流程、圣经神学与圣约教育分析。
- 三份普世信经的历史、结构、异同比较；三项联合信条阅读路径。
- CCI 官方中文原文入口与本站原创背诵提纲分开。没有全文转载许可，不复制现代中文译文、不用其他译本冒充；没有声称读完该站全部内容。
- 五种地图入口：Google、OpenStreetMap 内嵌；Bing、Apple、GeoHack 官方新窗口。离线 SVG 始终保留。在线地图受地区、网络、服务商限制，不保证全球无故障。
- 六种段落笔记样式，导入/导出 JSON；文本变化时不跳到错误段落。笔记保存在浏览器，域名迁移请先在旧站导出、再在新站导入。
- 小屏笔记面板越界修复，打开笔记时收起导航；轻量局部过渡、减少动画支持。
- 20 个学习区段、31 项核心与关联书目、四级编号目录、可隐藏页眉与可调宽目录。

## 恢复点与运维

更新前 v8 保存为 tag/release：`v8-snapshot-20261130-before-v9-GTstudy`，提交 `53f2119eec544e684f5057c97b817ff92e90ed39`。更新不更改仓库名称或ID。

上版地址保留记录：
- https://classical-education-20261114-v8-gtstudy.surge.sh/
- https://classical-education-20261114-v8-gtstudy.vercel.app/


更新前 v7 保存为 tag/release：`v7-snapshot-20261114-before-GTstudy`，原提交 `2d189eab452931d33c7992d03e6967a20d5b6ccc`。
可从 Releases 下载完整源码，或在新分支检出标签；重新构建后再部署。不要强制覆盖历史。

构建：`python build.py`。将六个页面及所需静态资源同步生成到 `public/` 和 `docs/`。短片素材已纳入源码；若需重制，使用 `python media/make_garden.py`（Pillow、FFmpeg、Noto CJK）。
GitHub Pages 从 main 分支 /docs 发布。Surge 发布 public；Vercel 使用现有项目、静态输出 public。
Surge/Vercel 本次通过 API 发布，并未配置 Git 自动部署。凭据不在仓库中。
验证记录见 [QA.md](QA.md)。

## 内容边界

主读 Kevin Clark 与 Ravi Jain 的《自由教育传统》。已有资料支持范式和目录解读，但没有全书正文，不声称逐页重建原著。31 项书目不是所有相关出版物的穷尽目录。未确认的译者、中文版本及年份明确标注。
v10 使用本地 MP4、字幕与海报文件。移动设备及低性能环境仍采用原生滚动和局部动效。

---

以下保留历次版本记录及旧地址（旧站不代表 v8）：

# 自由教育传统｜基督教古典教育哲学深读

2026-10-23 v7。主读 Kevin Clark 与 Ravi Jain 的 The Liberal Arts Tradition。
依用户题名、目录、树图照片及作者/出版社公开资料，加入原创概念解读、欧陆改革宗评析和教学案例。
王怡、苏炳森等文集只作为延伸书目，不再作为主读。没有获得本书全部正文，不声称逐页精读或复现全文。

## 访问

- GitHub Pages：https://07-je-gt-love-personal-20260918.github.io/cce-reformed-study-20261012-v1/
- Surge：https://cce-reformed-study-20261012-v1.surge.sh/
- Vercel：https://cce-reformed-study-20261012-v1.vercel.app/
- 仓库：https://github.com/07-Je-GT-Love-Personal-20260918/cce-reformed-study-20261012-v1

保留原网址，内容版本为v7。

## 本次更新

新增六地教育历史与文化地图：雅典、希波、巴黎、日内瓦、海德堡、多特。历史事实附来源，教育意义单独标为原创分析。无诸王时间线。
Natural Earth 内置 SVG 地理图与概念图可离线显示；OpenStreetMap / Google Maps 在线地图手动加载，可切换或关闭，不能保证全球所有网络可达。
右下角折叠导航提供返回、前进、顶部、底部、主页、目录与笔记。段落支持四色标记、个人文字笔记、本机保存及 JSON 导出；不跨域或跨设备同步。
移除固定页眉实时模糊、采用每帧合并的滚动进度更新、缓存搜索文本、在线地图按需加载；长距离锚点立即定位，避免长文平滑跳转过程中的空白帧。



页眉可隐藏与恢复，并记住偏好；目录右侧拖动调宽，支持方向键及宽度记忆；各级分支可独立折叠，一键展开。
补充教育目的与结果、跨学科证据、圣约教养与认信应用；增加可暂停的四问记忆台及暂藏提示练习。

目录与正文标题采用层级编号（1、1.1、1.1.1、1.1.1.1）；保留左侧目录按钮。
新增全书论证链、四类教育关系、七艺联系辨析、理想弦长互动模型、课程闭环动画和五组概念区别。
动画由用户启动、可暂停；离开页面自动暂停。波动尊重系统减少动态偏好，模型不播放声音。

## 内容

19个学习区段：教育本质、圣经框架、本书深读、课程设计、六种教学方法、实践案例、改革宗辨析、复习、31项书目及来源。
从公开页面移除诸王时间线、旧年代回忆和相关地图；旧源码仍可由Git历史找回。
四部分导读；七艺逐项；七附录阅读问题；10题答案；3个教学案例；八次共读安排。
顶部左侧目录按钮、四级可隐藏目录、目录深度调整、搜索、教育树节点播放、主题切换、字号调整、中文书目筛选与10张本书概念回忆卡。
所有核心内容平铺，图形、样式和脚本内嵌，可离线阅读；外链需要联网。

## 构建与更新

```sh
python3 build.py
```

- atlas.py：历史与文化导读、内置地理图和来源。
- enhancements.js / enhancements.css：地图、导航、个人笔记与性能调整。
- framework.py：教育本质、课程设计、六种方法、难点与行动。
- visuals.py：原创概念补充、互动模型与课程闭环。
- lat.py：当前主读、照片目录、原创评析、树节点和教学案例。
- books.py：31项主题书目，区分正式中译、用户中文文本及未核实状态。
- content.py：保留历史、地图、认信与前期研究素材；并非所有素材均渲染进新版。
- app.js、styles.css：交互与响应式样式。
- land.json：Natural Earth公有领域底图。
- build.py：输出public/index.html与docs/index.html。

GitHub Pages从main的/docs发布；Vercel与Surge发布public目录。
Vercel通过授权API发布，目前尚未连接此仓库的Git自动部署。
不将密钥、密码、令牌写入源码或提交。

## 校验与边界

核对锚点、唯一ID、JS执行及主要交互；部署后比较公开HTML与本地文件的SHA1。
已在云端浏览器检查桌面布局与390px宽度嵌入预览，修复手机笔记面板越界；未做真实手机硬件性能测试。
响应式样式使用自然文流、可换行网格、移动端单列与局部表格滚动；在线地图在预览浏览器遇到WebGL限制；内置地理图与内容不受影响。
目录模糊处保留未定；中文文本未见版权页，不猜译者、出版方或年份。
原创导读与实际可核实目录分别标注。参考框架网址：https://classical-christian-education-study-continental-20261012.surge.sh/#sec-lat
