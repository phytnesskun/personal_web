# Bingkun Qi personal website

亓炳堃的中英文个人网站。本项目于 2026-10-25 从 Windows 迁移备份恢复。

## 版本与目录

- `dist/`：当前发布文件与可编辑 HTML/CSS/JS/JSON，作为预览和后续修改的基准。
- `build.py`：2026-10-26 从原 Sites 源仓库恢复的当前生成器，负责中英文入口、静态文字、元数据和站点地图。
- `legacy-source/`：可构建的旧源码快照，包含原 README、`build.py` 和自己的 `dist/`，共 50 个文件。它不代表较新发布版的完整源码。
- `.openai/hosting.json`：保留原 Sites 项目身份用于历史追溯；轻量服务器部署使用 `deploy/lighthouse/`，网站文件仍为顶层 `dist/`。

旧构建器保留在 `legacy-source/` 内，不要把其输出复制到顶层 `dist/`。当前生成器已与迁入的发布文件核对：重新构建仅有换行符差异。GitHub 与 Sites 的提交历史以普通合并保留；原 Windows 未提交/未推送内容仍不在此确认范围内。

## 本地预览

在本项目根目录运行，无需安装第三方依赖：

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory dist
```

打开 <http://127.0.0.1:8765/>。页面通过 HTTP 加载 JSON，请勿直接双击 HTML 文件。

若需查看旧版，可使用另一个端口：

```sh
python3 -m http.server 8766 --bind 127.0.0.1 --directory legacy-source/dist
```

旧版构建需要 Python 3.9 或更新版本；该命令只更新 `legacy-source/dist/`：

```sh
python3 legacy-source/build.py
```

修改当前内容后，在根目录运行 `python3 build.py`，同步生成页面及站点地图。根路径资源链接要求网站部署在域名根目录；推送 GitHub 不等于发布 GitHub Pages。

## 2026-10-26 作品集更新

- 首页新增三个精选案例：3D 伏安法虚拟实验室、原创受力分析课例、繁荣之路经济决策游戏，均有中英文页面。
- 物理演示由 6 个扩为 12 个；ESAT 案例补充练习、解析、错题统计与再练习的流程。
- 教学页保留原波动互动课，并提供完整受力分析样章：学生题纸 5 页、解答与评分点 4 页、教师教案 3 页。
- 虚拟实验室截图来自 `virtual lab/docs/qa/` 的实际原型；游戏截图来自既有游戏 QA。受力图及三份 PDF 来自原创备课目录 `BPHO and Physics Bowl/备课/第01讲_受力图与牛顿第二定律/`。未附官方试卷原卷或学生数据。
- 虚拟实验室标为本地原型，课例标为待试教；不声明已验证的学生学习成效。游戏试玩地址本次返回 HTTP 403，暂不显示启动按钮。物理演示沿用独立实验室的访问权限。

日常内容在 `dist/assets/content.json` 中维护，页面生成后可运行：

```sh
python3 build.py
python3 scripts/check_site.py
node --check dist/assets/app.js
node --check dist/assets/enhancements.js
node --check dist/assets/wave-lab.js
```

本轮检查：37 个 HTML（24 个本地化入口、12 个兼容入口和 1 份讲义）、823 处本地引用、页面元数据与 PDF 文件格式通过；3 份 PDF 经 HTTP 下载哈希比对通过。浏览器检查了中英文新案例、ESAT 与教学页、语言切换、案例步骤、390px 手机布局和菜单 Escape 关闭，未发现 JS 错误或横向溢出。

## 2026-10-30 · 本地整合 3D 电阻实验

- 个人站首页及中英文实验介绍页提供“进入 3D 实验”入口，实际体验页为 `/lab/resistance/`，以 `?lang=zh` 或 `?lang=en` 指定语言。
- 实验完整保留自己的布局；页头可返回对应语言的项目介绍。切换语言不清空实验，刷新或离开实验会清空接线和记录。
- 发布文件包含 Three.js MIT 许可。`dist/lab/resistance/release.json` 记录来源仓库、精确提交、构建路径及文件 SHA-256；首次接入来源提交为 `f477a3264c4f79fce705ef0ab969f920fd409100`。
- 更新实验时，从已安装依赖且构建输入已提交的实验源码工作区重新导入，再运行个人站构建和检查：

```sh
python3 scripts/import_virtual_lab.py '/Volumes/Bingkun2TB/virtual lab'
python3 build.py
python3 scripts/check_site.py
node --check dist/assets/app.js
node --check dist/assets/enhancements.js
node --check dist/assets/virtual-lab-site.js
```

导入脚本固定使用 `/lab/resistance/` 作为资源路径，构建中间文件保留在已忽略的 `qa/` 中。个人站日常构建保留实验子目录；只需在实验更新时重新导入。服务器上仅需托管整个 `dist/`，不需要 Node.js 或数据库。十二课物理演示仍是独立网站。

本次为本地整合，尚未发布或更改域名。Chrome 实测七线接线、闭合开关得到 1.000 V / 0.100 A、手动记录 10.0 Ω，切换英文保留记录；滑片 75% 时为 1.200 V / 0.120 A。手机模拟视口用于检查布局，尚未进行手机实机触控测试。

## 2026-11-04 · 公开物理实验库入口

- 中英文首页同步当前实验库的全部 31 个学习入口，覆盖 AS、A2、P3/P5 内容，另说明 15 个配套活动页；各主题保持独立直达链接。
- 首页与教学页更新数量、范围和公开访问说明，新增完整实验库入口。31 个学习入口包括仪器读数与作图工作台，不表示 31 套完整测量实验或完整考纲覆盖。
- 保留原 12 张卡片图，新增 19 张原创 SVG 示意图；目录以本次发布的 `catalog.mjs` 顺序为准。
- 实验库地址：<https://caie-physics-lab.bingkunq.chatgpt.site/>。配套测量及任务单在对应主题中打开。
- 本次修改依据线上源版本，仅发布物理演示目录更新；本地保留较新的 3D 实验整合。
- Sites 版本 4 已部署成功，发布源提交 `5c42e820dae507af8998558bb5a40c6f3f7f0b0a`；个人域名为 https://bingkun.me/。本地构建另包含尚未发布的 3D 实验，不能把整个本地目录直接覆盖本次线上版本。

## 迁移来源与校验

来源基目录：

```text
/Users/bingkunqi/Documents/windows迁移/migration-stage-2026-10-24_115737Z/mac-recovery/run-20261024-210545/
```

- 当前 `dist/` 来自 `projects/web-personal-current/dist/`，原发布包为 `payload/web-portal-dist/caie/work/personal-physics-hub-deploy.tar.gz`。
- `legacy-source/` 来自 `build-checks/web-source-snapshot/`；原始提取基线仍保存在来源目录的 `projects/web-source-snapshot/`。
- 原文件保留不动，旧 `.venv/` 未迁入；Python 环境无需随源码备份。
- 迁入后逐文件 SHA-256 核对通过：当前发布版 54 文件 / 906,811 字节，旧源码 50 文件 / 903,224 字节。
- 当前发布版全部 54 个文件通过本地 HTTP 内容校验；两版共 6 个 JavaScript 文件通过 `node --check`；浏览器中文首页及英文切换已验证。
- 迁入后的旧构建器成功生成 18 个双语入口和 9 个兼容入口，构建前后全部 104 个迁入文件的哈希保持不变。
- Git 历史接续 `phytnesskun/personal_web` 的原 `main` 提交 `8e872b61064ab4351d4bde14ed0f3a062137d206`；该版本与旧源码快照仅有换行符差异。

外部题库、实验室、反馈系统与论文链接不是本仓库源码的一部分，迁移校验不代表其在线状态；本轮新增物理演示链接另外进行了访问检查。

All rights reserved unless the owner chooses a separate license. Linked papers and external tools retain their respective rights.

## 2026-11-05 · 迁至现有轻量服务器根路径

- 服务器公网 IPv4：`43.142.132.131`。本次实测为 2 核、约 2GB 内存、40GB 系统盘。
- 个人站部署在 `/home/ubuntu/personal-website/`，当前发布目录为 `site/releases/20261105-portfolio/`，`site/current` 指向该目录。只发布 `dist/`；源码、备份及环境配置不在网站根目录内。
- 独立 Caddy 容器 `personal-site-caddy` 提供静态网页，配置模板位于 `deploy/lighthouse/`，避免沿用原 ESAT 编排的应用依赖。新站证书数据单独保留在 Docker 卷中。
- 正式规范域名改为 `https://bingkun.me`，构建器、检查器、canonical、分享地址及站点地图已同步更新。域名解析和 HTTPS 仍需在阿里云 DNS 指向服务器、确认备案接入且签证书后验收；IP HTTP 验收不能替代域名 HTTPS 验收。
- ESAT 应用容器 `esat-prod-app` 及原入口 `esat-prod-caddy` 已暂停。数据库容器保留运行、未对公网映射端口，原数据库卷 `esat-practice_pgdata_prod` 和应用镜像保留。`/esat/`、`/login`、`/register` 返回 503 暂停说明；`/api/*` 不回退到个人主页。
- 停止应用写入后生成最终 PostgreSQL 备份，使用 `pg_restore --list` 和 `pg_restore --file=/dev/null` 验证可读取，并将离机副本与服务器文件进行 SHA-256 比对。服务器备份目录为 `/home/ubuntu/personal-site-migration-20261105/`；本地私有备份在被 Git 忽略的 `work/lighthouse-migration-2026-11-05/` 中。不可将这些文件提交或放进 `dist/`。
- 本轮验证：38 个 HTML、24 个本地化入口、829 处本地引用通过；102 个发布文件在内部测试入口和公网根路径逐文件 SHA-256 核对。中英文首页、ESAT 介绍页和 3D 实验入口返回 200。31 个物理学习入口与迁移前完全一致。未进行本轮浏览器交互复测。

当前 IP 测试阶段如需紧急回到原 ESAT：先停止个人站容器，再启动原 `esat-prod-app` 和 `esat-prod-caddy`；正常情况下直接复用原数据库卷，无需导入备份。域名 HTTPS 启用后，回退应保留新的 HTTPS 入口，仅调整其路由，不可直接以旧的仅 HTTP 入口替换。

## 2026-11-06 · 物理目录按考纲排序（服务器、DNS和443通过；备案拦截待处理）

中英文physicsHub的31项按9702 Topic顺序重排，与演示站v5一致，保留每项网址/ID、卡片及其他网站内容。构建与38 HTML/829处本地引用检查通过。

SSH登录恢复后，已将来源提交 `9c647571a8f02691c11035a2f09f46f0e1e6f3d4` 的4个排序文件部署到 `/home/ubuntu/personal-website/site/releases/20261106-syllabus-order-9c64757/`，并切换 `site/current`。旧 `20261105-portfolio` 目录保留。服务器102文件逐项核对，仅内容JSON和中英/兼容首页4文件改变，其余98文件未变；公网IP的4个HTTP响应逐文件SHA-256与来源一致，ESAT暂停页仍为503。

当前 [IP入口](http://43.142.132.131/)的新排序已通过HTTP与文件核对。用户修改DNS后，权威、系统和独立1.1.1.1解析均已返回 `43.142.132.131`，切换初期曾观测到HTTP 308。此前旧Cloudflare指向及403已不作为当前阻塞。

用户放行443后，独立TCP检查已可连接；正常SNI与证书校验的TLS握手仍被重置，未取得证书。保持Caddy配置内容不变、平滑重载后，TLS-ALPN-01及HTTP-01域名验证仍失败，不能标为HTTPS已通过。

本轮GET访问域名首页及验证路径，均返回302并跳到 `https://dnspod.qcloud.com/static/webblock.html?d=bingkun.me`；目标页标题为“备案”。腾讯公开状态查询返回 `GovStatus=false / LandedStatus=false / AuditTicket=false / Ban=false`，用户也已确认尚未办理ICP备案。剩余阻塞是腾讯云的备案/接入限制。腾讯官方说明见[备案概述](https://cloud.tencent.com/document/api/243/18907)。

DNS、服务器排序和公网443阶段已完成。2026-11-06用户已决定**保留当前服务器，办理ICP备案**；继续使用现有解析与发布目录，旧个人Sites副本不作为本次发布目标。正式域名HTTPS及浏览器交互继续待验收。

### 已确定的备案路线与本人操作

技术信息：网站域名 `bingkun.me`，服务类型为网站/域名；当前腾讯云轻量应用服务器公网IP为 `43.142.132.131`。网站已部署31个按考纲排序的物理学习入口，来源提交及发布目录见上文。具体主体性质、网站名称、服务分类和备案省份须按实际情况及管局要求填写，当前尚未核定，也未提交备案申请。

1. 用户登录[腾讯云ICP备案控制台](https://console.cloud.tencent.com/beian)，使用持有这台服务器的账号，完成账号实名认证并验证备案类型。如果本人主体在工信部从未备案，按[首次备案指引](https://cloud.tencent.com/document/product/243/97668)办理；如已有主体记录，以控制台识别结果为准。
2. 在控制台核对服务器资格：境内节点、包年包月、累计购买不少于3个月（含续费），且备案期间剩余有效期不少于1个月，绑定境内公网IP（不支持EIP备案）且带宽非零。这些是[官方云资源条件](https://cloud.tencent.com/document/product/243/18908)，当前未读取账户订单和到期时间，不能视为已满足。个人账号直接选择本账号符合条件的资源，不要求生成备案授权码；个人账号本身也不能生成授权码。
3. 核对 `bingkun.me` 的实际注册商、到期时间与实名信息。DNS使用阿里云不等于域名注册商已核定；域名需有效、实名且与备案主体一致，境外注册商注册的域名不能直接备案。新完成实名通常需等待约3天同步，详见[域名准备要求](https://cloud.tencent.com/document/product/243/18905)。腾讯云已[公告支持.me后缀](https://cloud.tencent.com/product/events/detail/3658)，后缀支持不代替实际注册商和实名核验。
4. 本人在官方流程中填写真实主体及网站内容、上传所需证件并完成视频核身、确认承诺、提交审核及短信核验；网站名称和服务分类按实际内容及所选省份规则确认。若选择个人备案，备案名称需体现内容，不能只填域名、姓名或纯英文，详见[网站命名建议](https://cloud.tencent.com/document/product/243/11740)。身份证照片、号码、验证码及账户凭证不进入本工程或聊天记录。

当前阶段是**路线与技术交接准备完成，账户资格待核对，备案待本人提交/审核**；没有代填身份资料、购买资源、转移域名或更换部署。原有备案拦截证据沿用本日上一检查点，本轮只核对官方要求和记录，不重复触发证书申请，也不声称重新验过公网。

备案通过后依次验收：腾讯云解除域名拦截；Caddy取得可正常验证的正式域名证书；HTTPS首页、中英文入口及内容JSON与上述发布文件匹配；ESAT暂停路由仍返回503；补入真实备案号及官方查询链接后再核对页面。备案号必须取自通过结果，不能预填或套用他人号码。生产浏览器交互另行检查，软件发布不能代签实体预演或课堂试用。

后续本人事项另记：按腾讯云[备案后处理](https://cloud.tencent.com/document/product/243/97668)指引，ICP备案完成且网站实际开通后30日内提交公安联网备案；本项与ICP备案、HTTPS验收分开登记，目前尚未执行。


原始服务器与HTTP记录保存在已忽略的 `work/syllabus-order-20261106/`；汇总证据见[二维项目发布核验](</Volumes/Bingkun2TB/virtual lab/物理演示/qa/syllabus-order-20261106.json>)，Vault现有模拟总览同步当前结论。

## 2026-12-07 · 学习平台与创作作品介绍

- 首页展示六个精选：物理一站式学习平台、Qi Lab、柯尼斯堡的基尔霍夫、建安家书、又七郎天下记、重生为玛丽。新增 `/zh/projects/`、`/en/projects/` 总览，按学习与教学、科学与人文影像、漫画与剧情分组。
- 中英文各 15 个项目；新增七个介绍。教学页加入一站式平台说明，关于页补充创作方向，原题库、研究、课程资源与 31 项物理目录保留。
- 新项目采用七张原创 SVG 概念封面。尚未选定公开版本的漫画、音视频和完整学习平台仅提供介绍；上海冬蚊首期链接依据 2026-12-07 的双平台发布记录。
- Qi Lab 的平台范围与已接入的伏安法演示分别说明；未导入新的三维实验版本。现有实验发布哈希和两张原型截图保留。
- 本地检查通过：62 个 HTML、40 个双语入口、1,744 处本地引用；40 个双语页面通过 Node VM 渲染检查；133 个发布文件经本地 HTTP 下载后逐文件匹配。未进行本轮浏览器视觉、手机实机或媒体播放验收。
- 采用素材、验证和实际发布结果记录在专属 Obsidian 库 `/Volumes/Bingkun2TB/个人网站`；各平台完整服务的发布与本次作品介绍分开记录。
- 已从提交 `b98402ae46680ffebdb91d7d547d824efe4572a3` 发布至 `site/releases/20261207-portfolio-b98402a/`；公网 HTTPS 的 133 个文件逐文件哈希匹配，首页、总览、新详情与伏安法返回 200，ESAT 暂停路由仍为 503，API 不回退到个人首页。旧版本目录保留。
- 部署注意：`site/current` 必须使用 `releases/<版本>/` 的相对软链接，容器挂载范围是 `./site:/srv/personal`。本次切换最初使用宿主机绝对路径，公网检查发现 404 后已改为相对路径，并完成上述全部复核；无需重启 Caddy 或更改配置。
