---
layout: default
title: "Horizon Summary: 2026-12-13 (ZH)"
date: 2026-12-13
lang: zh
---

> 从 1297 条内容中筛选出 25 条重要资讯。

---

1. [联发科 mt\_wifi 驱动漏洞致 WPA2/WPA3 认证绕过、密钥恢复与预认证拒绝服务](#item-1) ⭐️ 8.0/10
2. [边境系统漏洞导致世界领导人护照数据泄露](#item-2) ⭐️ 8.0/10
3. [关键 Windows NemesIIS 漏洞遭大规模利用](#item-3) ⭐️ 8.0/10
4. [特朗普对泽连斯基提高音调 施压其前往莫斯科谈判](#item-4) ⭐️ 8.0/10
5. [世界领导人齐聚迈阿密出席特朗普主办的 G20 峰会](#item-5) ⭐️ 8.0/10
6. [美国对量子技术实施全球出口许可管制](#item-6) ⭐️ 8.0/10
7. [日本宣布 4100 亿美元五年防务计划](#item-7) ⭐️ 8.0/10
8. [俄罗斯石油产量下降 9% 炼厂开工率跌至苏联解体后最低](#item-8) ⭐️ 8.0/10
9. [路透独家：被指间谍关联的中国机构资助欧美研究](#item-9) ⭐️ 8.0/10
10. [美空军因发现中国代码限制 Platform One 平台](#item-10) ⭐️ 8.0/10
11. [加迪·艾森科特在国会投票后成为以色列新总理](#item-11) ⭐️ 8.0/10
12. [副总理张国清接任上海市委书记 陈吉宁落马后不到两周](#item-12) ⭐️ 8.0/10
13. [BBC 调查国企岗位买卖骗局 毕业生被骗 23 万元](#item-13) ⭐️ 8.0/10
14. [德国二战后首个极右翼州政府宣誓就职](#item-14) ⭐️ 8.0/10
15. [赖清德宣布十年行动方案 推动台湾千亿美元投资](#item-15) ⭐️ 8.0/10
16. [荷兰寻求欧盟盟友共同反对美国 MATCH 法案维护阿斯麦对华销售](#item-16) ⭐️ 8.0/10
17. [美联储再加息 25 基点 特朗普批沃勒不愿推动降息](#item-17) ⭐️ 8.0/10
18. [英伟达（NVIDIA）CEO 黄仁勋在国会听证会面临刑事疏忽指控](#item-18) ⭐️ 7.0/10
19. [阿联酋被指施压联合国调查员 涉苏丹走私武器](#item-19) ⭐️ 7.0/10
20. [华为预警终端业务未来两年或遇暂时困难](#item-20) ⭐️ 7.0/10
21. [美国在马杜罗被捕后向委内瑞拉运送超 5 亿美元现金](#item-21) ⭐️ 7.0/10
22. [加拿大启动首个海外间谍机构以实现战略自主](#item-22) ⭐️ 7.0/10
23. [英国寻求特朗普支持为贫困国家达成重大债务协议](#item-23) ⭐️ 7.0/10
24. [朝鲜威胁将日本导弹部署地列为战略武器打击目标](#item-24) ⭐️ 7.0/10
25. [也门胡塞武装声称袭击吉达港和沙特输油管道](#item-25) ⭐️ 7.0/10

---

<a id="item-1"></a>
## [联发科 mt\_wifi 驱动漏洞致 WPA2/WPA3 认证绕过、密钥恢复与预认证拒绝服务](https://www.openwall.com/lists/oss-security/2026/12/12/5) ⭐️ 8.0/10

2026 年 12 月 12 日，安全研究员 Mohammed al-Ramadany 在 GL.iNet GL-MT6000 路由器上测试后披露，联发科（MediaTek）专有的 mt\_wifi 接入点驱动存在严重漏洞。攻击者无需密码即可绕过 WPA2 和 WPA3 认证接入网络，还能恢复 WPA3 SAE（Simultaneous Authentication of Equals，同时认证对等体）会话密钥，并在认证前触发路由器重启实施拒绝服务攻击。他检查的所有固件版本均未修复上述漏洞。 联发科芯片几乎是全球消费级与专业级路由器的标配，覆盖 UniFi、TP-Link、MikroTik、GL.iNet 及 OpenWRT 等品牌，受影响设备数量达数百万台。认证绕过与 SAE 密钥恢复直接破坏了 WPA3 的安全承诺——WPA3 旨在防止离线字典攻击并强化初始密钥交换。预认证拒绝服务则让未认证攻击者能远程强制路由器重启，瘫痪网络可用性。 研究员的详细技术分析发布于 subjective.work/blog/saenguine/en.html，披露信息于 2026 年 12 月 12 日出现在 oss-security 邮件列表。预认证拒绝服务涉及 build\_owe\_dh\_ie\(\) 函数的空指针解引用，关联 CVE-2024-20137。据报道联发科已修复 mt\_wifi 驱动中的 80 个缺陷，但尚不清楚新披露漏洞对应的具体 CVE 编号，也未知各厂商是否已向终端用户推送固件更新。

hackernews · throwaway887228 · 12月13日 01:42 · [社区讨论](https://news.ycombinator.com/item?id=50867581)

**背景**: 联发科是家用及中小企业路由器 Wi-Fi 芯片的主导供应商，其专有 mt\_wifi 驱动运行在 TP-Link、UniFi、MikroTik、GL.iNet 等品牌的海量接入点上。WPA3 于 2018 年由 Wi-Fi 联盟批准，用 SAE（同时认证对等体）取代 WPA2 的四次握手，提供前向保密并抵抗离线密码猜测。2026 年 10 月博通（Broadcom）Wi-Fi 栈中发现同类解析器漏洞，显示主流芯片厂商的专有无线驱动存在系统性缺陷模式。

**社区讨论**: 社区讨论强调联发科在路由硬件中的普及度，用户指出即便“禁用” WPS 功能，历史上仍常存在漏洞。评论者询问 UniFi、TP-Link Omada、Firewalla、MikroTik 等专业级设备是否受影响，并将其与近期博通 Wi-Fi 漏洞对比——后者允许未认证远程代码执行，却未获博通分配 CVE 编号。

**标签**: `#cybersecurity`, `#vulnerability`, `#MediaTek`, `#router`, `#WiFi`

---

<a id="item-2"></a>
## [边境系统漏洞导致世界领导人护照数据泄露](https://arstechnica.com/security/2026/12/the-passport-data-of-world-leaders-was-exposed-by-flaws-in-border-systems/) ⭐️ 8.0/10

安全研究员 Eaton Zveare 发现六国移民系统存在漏洞，导致数百万旅客的护照扫描件、生物识别数据和出入境记录外泄，受害者包括多国领导人、科技高管 Sam Altman 与 Bill Gates、王室成员以及 Prince Harry 和印度总理 Modi 等名人。漏洞位于提前乘客信息系统（APIS，Advance Passenger Information System）与自动边检电子闸机（e-gate）中，这些系统负责处理航班起降前强制提交的乘客名单。 此次泄露将国家安全与个人隐私推向风口浪尖，完整暴露了多国元首及全球影响力人物的行踪轨迹，使实体跟踪、身份冒用和定向监控成为现实威胁。由于 APIS 数据库因国际法规强制要求而集中存储护照号、生物特征模板与完整行程，单一漏洞即构成系统性风险，个别旅客或发证国无法自行规避。 Eaton Zveare 报告称六国系统允许未授权访问护照扫描件、生物识别数据与出入境历史，明确点名的高调受害者包括 Sam Altman、Bill Gates、Prince Harry 与印度总理 Modi。该研究员形容边境基础设施安全如同「瑞士奶酪」，意指 APIS 与 e-gate 组件存在多处独立失效点。涉事政府尚未公开确认补丁时间表或协调披露进度。

rss · Ars Technica · 12月11日 19:00

**背景**: 提前乘客信息系统（APIS）依据 ICAO（国际民航组织）与各国法规强制要求航空公司在起飞前向目的地边检机关传输乘客名单，内容含护照号、出生日期与国籍。这些数据驱动自动边检电子闸机（e-gate）核验符合 ICAO Doc 9303 标准的电子护照芯片，该标准规定了基本访问控制（BAC）与密码认证连接建立（PACE）等芯片认证机制。2026 年 9 月越南关联的 APIS 泄露事件已暴露 2.2 亿条旅客记录，证明了预抵达数据集中采集架构构成的高价值攻击目标。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cbp.gov/travel/travel-industry-personnel/advance-passenger-information-system">APIS: Advance Passenger Information System - U.S. Customs and ...</a></li>
<li><a href="https://www.bleepingcomputer.com/news/security/220-million-traveler-records-exposed-in-vietnam-linked-apis-leak/">220 million traveler records exposed in Vietnam-linked APIS leak</a></li>
<li><a href="https://www.icao.int/publications/doc-series/doc-9303">Doc 9303 - International Civil Aviation Organization (ICAO)</a></li>

</ul>
</details>

**标签**: `#cybersecurity`, `#data breach`, `#border security`, `#international security`, `#privacy`

---

<a id="item-3"></a>
## [关键 Windows NemesIIS 漏洞遭大规模利用](https://arstechnica.com/security/2026/12/critical-windows-vulnerability-is-under-mass-exploitation-by-dozens-of-adversaries/) ⭐️ 8.0/10

截至 2026 年 12 月 11 日，被称为 NemesIIS（CVE-2026-142748）的关键 Windows 漏洞正被数十个黑客组织大规模利用，已有数千家组织遭入侵。微软已针对 IIS（互联网信息服务）和 ASP.NET 框架（微软 Web 开发框架）中的这项未经身份验证的远程代码执行（RCE）漏洞发布紧急补丁，其 CVSS（通用漏洞评分系统）评分高达 9.8。研究人员确认至少 2,261 台主机、约 1,437 家组织受到影响。 该漏洞影响全球企业、政府和云服务商广泛使用的 Windows Server 和 IIS（互联网信息服务）平台，攻击者可利用 ASP.NET 运行时编译缺陷实施无需身份验证的代码注入。由于利用无需认证且默认 IIS 网站即可受攻击，攻击面极大，许多受害者可能尚不知情。数十个不同威胁行为者的大规模利用表明这是一场「混战」，可能导致大规模数据窃取、勒索软件部署及关键基础设施的持久访问。 漏洞源于 ASP.NET 在.NET 框架（.NET Framework）上运行时的代码编译机制，攻击者可窃取机器密钥并部署如 Godzilla 后渗透框架等恶意软件，微软威胁情报团队在 2025 年 2 月已观测到此类活动。微软将该漏洞评为「关键」级并确认正在被积极利用，敦促所有 Windows 和 Windows Server 用户立即安装紧急补丁并重启受影响服务。Qualys 和 Tenable 已发布检测特征，Huntress 报告称运行 ASP.NET 的 IIS 服务器正遭主动攻击。

rss · Ars Technica · 12月11日 05:02

**背景**: ASP.NET 机器密钥是用于表单身份验证和视图状态加密与哈希的加密机密，其泄露风险至少从 2025 年起已为人所知，当时微软记录了利用公开静态密钥的攻击。NemesIIS 漏洞（CVE-2026-142748）将威胁从密钥窃取升级为 IIS/ASP.NET 栈中的直接预认证远程代码执行。这延续了 PrintNightmare 和 Zerologon 等关键 Windows 基础设施漏洞的模式，因活跃利用而触发紧急带外补丁。

<details><summary>参考链接</summary>
<ul>
<li>NemesIIS (CVE-2026-142748) FAQ: IIS and ASP.NET RCE | Tenable®</li>
<li>Exploitation of NemesIIS (CVE-2026-142748) Targets IIS Servers Running ASP.NET | Huntress</li>
<li><a href="https://www.microsoft.com/en-us/security/blog/2025/02/06/code-injection-attacks-using-publicly-disclosed-asp-net-machine-keys/">Code injection attacks using publicly disclosed ASP.NET ...</a></li>

</ul>
</details>

**标签**: `#cybersecurity`, `#Windows`, `#vulnerability`, `#mass exploitation`, `#NemesIIS`

---

<a id="item-4"></a>
## [特朗普对泽连斯基提高音调 施压其前往莫斯科谈判](https://www.theguardian.com/us-news/2026/dec/12/trump-zelenskyy-phone-call-ukraine-russia) ⭐️ 8.0/10

据《金融时报》（FT）报道，2026 年 12 月 12 日，美国总统特朗普与乌克兰总统泽连斯基进行了一次长达 50 分钟的紧张通话，特朗普在通话中提高音调，质疑泽连斯基结束战争的诚意，并施压要求泽连斯基前往莫斯科与俄罗斯总统普京直接谈判。 美国总统直接施压乌克兰与俄罗斯谈判，标志着美国政策的重大转向，可能削弱乌克兰的谈判筹码和西方阵营的团结。此次通话发生在 G20（二十国集团）峰会前夕，暗示特朗普可能寻求与莫斯科快速实现外交重置，从而改变这场已持续近五年的战争走向。 通话时长 50 分钟，由《金融时报》（FT）于 2026 年 12 月 13 日披露；特朗普敦促泽连斯基&quot;去莫斯科&quot;与普京达成协议；特朗普质疑泽连斯基是否致力于结束俄罗斯 2022 年发动的战争；路透社指出通话发生在 G20（二十国集团）峰会前夕。

rss · The Guardian - World · 12月13日 04:15

**背景**: 俄罗斯于 2022 年 2 月入侵乌克兰，引发了一场造成数十万人伤亡、数百万人流离失所的战争。特朗普多次声称能在 24 小时内结束战争，并批评美国对乌军事援助规模过大。泽连斯基坚持其和平公式，要求俄罗斯撤军、提供安全保障并追究战争罪责。自特朗普重返白宫以来，美乌关系多次起伏，曾因援助法案和矿产协议发生争执。

**标签**: `#US politics`, `#Ukraine war`, `#Russia-Ukraine conflict`, `#Trump`, `#geopolitics`

---

<a id="item-5"></a>
## [世界领导人齐聚迈阿密出席特朗普主办的 G20 峰会](https://www.theguardian.com/world/2026/dec/12/world-leaders-arrive-in-miami-for-g20-summit-hosted-by-an-embattled-trump) ⭐️ 8.0/10

约 35 个国家的领导人正抵达佛罗里达州迈阿密，出席由特朗普总统在其特朗普国家多拉尔迈阿密度假村主办的 G20 峰会，峰会于周一开始，随后在海湖庄园举行晚宴。议程涵盖伊朗和乌克兰战争、贸易争端、AI 治理及关税问题。特朗普在缺乏具体贸易协议、面临民主党控制国会的政治困境中主持会议。 此次峰会意义重大，因其涉及伊朗和乌克兰两场活跃冲突，并将为 AI 治理和全球贸易规则制定先例，直接影响中国等主要经济体。特朗普国内政治地位削弱可能削减美国谈判筹码，而以私人产业为会场引发道德质疑。结果可能重塑全球关税政策和技术标准。 副总统万斯在商业圆桌会议上敦促财富 100 强高管让工人&\#x27;分享繁荣&\#x27;，否则将面临&\#x27;社会主义&\#x27;风险，显示民粹主义转向。峰会前夕美众院通过法案拟禁中国汽车至 2042 年。特朗普预计将与越南签署贸易协议，并在海湖庄园宴请中国国家主席习近平。白宫坚称特朗普不会从自家产业主办峰会中获利。

rss · The Guardian - World · 12月13日 05:48

**背景**: G20 由 19 个主要经济体加欧盟和非盟组成，代表全球约 85% GDP。这是特朗普第二任期首次主办 G20，继 2025 年约翰内斯堡峰会后。特朗普&\#x27;美国优先&\#x27;贸易政策对盟友和对手均加征关税，自 2024 年以来未达成重大贸易协议。2026 年中期选举使民主党控制众议院，制约特朗普立法议程。2024 年里约和 2023 年新德里峰会聚焦气候融资和债务减免。

**标签**: `#G20`, `#international diplomacy`, `#Trump`, `#trade`, `#geopolitics`

---

<a id="item-6"></a>
## [美国对量子技术实施全球出口许可管制](https://news.google.com/rss/articles/CBMiwAFBVV95cUxQNFp6WHRQUVpHU0Fxb3p5NmtnbWFIZzV4amUwZmVZWWxHa0g0dE51ZEhjT1gyamdwazNtT1Z1dmJTOWR1emxRa3FBczB2cU15bEFsaG43ZEltX2ZualU3Y2NZUTVjNmtmQlRyQ0ZVWmxYSTl0M2RUR01PMXpacXh6TDE0dDlUX2pQRkZLUzFJVEF4RWlfbHlqTlh1ME9FeTgyMUNXSm9BZFlQRGJzdWlrdG4tNFhQLTdSeXljWFYwbWE?oc=5) ⭐️ 8.0/10

2026 年 12 月 11 日，美国商务部工业与安全局（BIS）在《联邦公报》发布临时最终规则，依据《出口管理条例》（EAR）对特定关键量子和半导体商品、软件及技术实施全球出口许可管制。新规针对量子计算开发必需的设备和软件，源于担忧量子计算进展可能破解 RSA 和椭圆曲线加密等广泛使用的加密标准。 许可要求直接影响对华技术转移，中国已通过合肥量子信息科学国家实验室等项目大量投资量子研究。通过管制稀释制冷机、量子控制电子设备及相关软件出口，美国旨在延缓对手向具备密码破解能力的量子计算机迈进，保护全球金融、军事和通信安全。 临时最终规则于 2026 年 12 月 11 日发布即时生效，设 60 天公众评议期。管制涵盖新增出口管制分类号（ECCN）4A906（量子计算机）和 4D906（量子软件）项下物项，并与通过瓦森纳协定协调的多边管制保持一致。BIS 声明该管制针对「对美国国家安全的迫在眉睫的威胁」。

rss · Reuters \(English\) · 12月12日 06:13

**背景**: 量子计算机利用数学家彼得·肖尔 1994 年发表的肖尔算法，可在多项式时间内分解大整数，威胁保护大多数互联网流量的 RSA 和椭圆曲线加密。NIST 在 2024 年经多年竞赛敲定三项后量子密码标准，并于 2026 年 10 月发布 IR 8547 指导向抗量子算法迁移。美国自 2022 年起逐步收紧半导体和量子出口管制，包括 2022 年 10 月先进计算芯片规则和 2026 年 1 月半导体制造设备多边框架。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nist.gov/pqc">Post-quantum cryptography | NIST</a></li>
<li><a href="https://csrc.nist.gov/projects/post-quantum-cryptography">Post-Quantum Cryptography | CSRC - NIST Computer Security ...</a></li>

</ul>
</details>

**标签**: `#US-China relations`, `#quantum technology`, `#export controls`, `#encryption`, `#technology policy`

---

<a id="item-7"></a>
## [日本宣布 4100 亿美元五年防务计划](https://news.google.com/rss/articles/CBMiswFBVV95cUxPcUlQbWdHS28wOU9rcnZoenl2TmgzN3c1NUdDaENaY2tKclotaFh0dzVNUS14UjVXeEJFaGRlY1l2V0tBWnI0c3V3cU9XQ3hvRTJCenB5SzNHbld4dk1BTDFEWGdEU0Z3VzFEbjZUUW1FXzNGUEpOTDBqbF94bWE2a1F1Tnpxd0lCYmlRNm5aQ3MzSG1UVG5oUzMxYXZZT1A0LUJUQTA0a0x2bmY1NWRhcmNDSQ?oc=5) ⭐️ 8.0/10

日本于 12 月 11 日公布未来五年斥资 66.3 万亿日元（约 4100 亿美元）的防务预算，较上一计划增长 54%，目标是到 2031 财年（FY2031）将军费占 GDP 比重提至 3%。首相高市早苗（Sanae Takaichi）接收了由佐佐江贤一郎（Kenichiro Sasae）主持的专家小组提交的报告。 这是日本二战以来最大规模军力扩张，回应美国要求盟友分担更多安全负担的呼吁，背景是中朝军事威胁上升。但 3% GDP 目标仍低于美方施压的 3.5%门槛，显示日美同盟内部的负担分担博弈。 五年总额 66.3 万亿日元远超上一计划的 43 万亿日元，涵盖反击能力（counterstrike capabilities）装备采购与美军更深度融合。计划未达美方要求的 3.5% GDP 红线，留下可能引发后续外交摩擦的缺口。

rss · Reuters \(English\) · 12月11日 21:57

**背景**: 日本和平宪法长期将军费限制在 GDP 1%左右。前首相安倍晋三推动 2%目标，2022 年《国家安全保障战略》正式确立大幅增额方针。中国海军快速扩张与朝鲜导弹试射为历届日本政府突破 1%上限提供战略理由。

**标签**: `#Japan`, `#defence spending`, `#geopolitics`, `#US-Japan alliance`, `#regional security`

---

<a id="item-8"></a>
## [俄罗斯石油产量下降 9% 炼厂开工率跌至苏联解体后最低](https://news.google.com/rss/articles/CBMiwAFBVV95cUxOaW9jVTVoQmpzdzZORmprMUcwNGJJNEppQ3BFRng1Y01pQjZoYXdsckx1U2xqYWc5U3ZlcXVlaGZtc2RiOVl5eVlTc2dsNW1KR09hZEQ4Wl9wVmZSMEY5X2dTbmNnQzAxbEtrdVpaLTNuaDZ0OEliU2RCNWEyTVhueXlLcERneTNGSm9ENmNQa3VDeGVsUUdmOVZtZWdMTkg5T1BiMFF3cXdabFp6dU1FeXdjWl9BRmtOV1NBSTR2b0s?oc=5) ⭐️ 8.0/10

2026 年 10 月至 11 月，俄罗斯石油产量下降近 9%，乌克兰无人机袭击炼油厂导致炼油活动跌至苏联解体后最低水平。国际能源署（IEA）报告称，11 月俄罗斯炼厂开工量为日均 330 万桶，创下后苏联时代新低。这标志着乌克兰针对俄罗斯能源基础设施的打击显著升级。 俄罗斯炼油能力大幅下降威胁全球石油供应稳定，俄罗斯是世界第三大石油生产国和主要成品油出口国。产量减少可能收紧全球柴油和汽油市场，推高中国、印度等主要进口国的采购成本。袭击也显示乌克兰具备打击俄罗斯纵深目标的能力，改变冲突战略格局。 IEA 数据显示 11 月炼厂开工量为日均 330 万桶，为苏联解体后最低。路透社 11 月 18 日独家报道称，自 10 月下旬以来乌克兰无人机袭击使俄罗斯炼厂合计原油加工量下降 45%。月度产量下降 9%既反映设施直接受损，也反映持续袭击威胁导致的运营中断。

rss · Reuters \(English\) · 12月11日 22:36

**背景**: 自 2024 年初起，乌克兰将无人机和导弹袭击俄罗斯炼油厂、油库和管道设施作为不对称作战战略一环。俄罗斯炼油部门和平时期日处理约 500-600 万桶，既满足国内需求又向欧洲和亚洲出口创汇。苏联时代遗留的炼厂设施老化，在西方制裁限制技术和备件获取下难以快速修复。2024 年春季袭击曾暂时关闭多座大型炼厂，但 2026 年 11 月的行动更具持续性和系统性。

**标签**: `#Russia-Ukraine war`, `#oil markets`, `#energy security`, `#geopolitics`, `#refinery attacks`

---

<a id="item-9"></a>
## [路透独家：被指间谍关联的中国机构资助欧美研究](https://news.google.com/rss/articles/CBMiugFBVV95cUxQbWU1bTkxY1VxZm5ZR1N1dmxWdjRfc2Vyek95YkxxT3pnVXFreGlOR2ZkZTlEUm9yRTBQajNrSEd0UXJkTEg5THNoNXJUTVNQQ19NSDhQVUFldGViR0FFa252OTdiczNRYzRodmQ2N1JJSzZKck1IVGZ6ZjhRbERYb183bVRBYkdyZy1kYUQxQUM2WTVvQlNadUhLTEoyaGttaEJoYzVLYmptczFieXJsVlFteEFDZFJPWXc?oc=5) ⭐️ 8.0/10

路透社 12 月 11 日独家报道，英国军情五处（MI5）指责协助中国推进间谍能力的某中国机构，已在欧洲和北美资助从事密码学、隐身技术等领域的研究人员。路透社通过学术数据库审查发现，该机构的全球研究资助范围此前未被披露。英国军情五处（MI5）曾于 2026 年 9 月发布「间谍警报」，敦促英国学者切断与该集团的联系。 此揭露可能引发中西方学术交流的新限制，各国政府将更严审查研究资助是否用于情报收集。接受资助的欧美高校和实验室可能面临调查或被迫退款，破坏国际科研合作。该案例凸显西方对通过学术渠道进行两用技术转移的日益担忧。 该机构资助涵盖密码学和隐身技术，两者均具明确军事用途。英国军情五处（MI5）2026 年 9 月的「间谍警报」点名该集团并敦促英国学者断绝往来，属罕见公开干预。路透社数据库审查显示，资助范围此前未被披露，暗示该网络多年隐蔽运作。

rss · Reuters \(English\) · 12月11日 14:32

**背景**: 英国军情五处（MI5）日益警告中国针对英国学术界和工业界的间谍活动，2022 年发布首份「间谍警报」，2023 年更新高校指导方针。美国亦通过「中国行动计划」（2018-2022）及持续的敏感技术出口管制强化科研安全。德国、荷兰等欧洲国家同样因两用技术顾虑，收紧对与中国实体学术合作的审查。

**标签**: `#China-US relations`, `#espionage accusations`, `#academic research funding`, `#geopolitics`, `#technology transfer`

---

<a id="item-10"></a>
## [美空军因发现中国代码限制 Platform One 平台](https://news.google.com/rss/articles/CBMixAFBVV95cUxQS3kxY0QtalBOMnpORzBMRm9xcG5teUNKZEhWQXFmTEx4ZFYzbFJtcVZoWE9mNGdJQXVvTl9FQXhUck9YSmVKTUtKcU5QT3FVNDVTeXJlMi1RSjhSakhlYWlBVnF0TExDWUhDX3h0a2s2akZyT0ZzSFNuQi1XM0FsVXJrcTJoNjU3c0FpTUVHUDBUdHppQnpKMFZOTk9LSVhhSnhCRnZ0UnlUWlJHdmJYbnNrX3Nqb3U3MTFjR01KenBVSlBj?oc=5) ⭐️ 8.0/10

12 月 10 日，美空军限制访问其旗舰 DevSecOps（开发安全运营）软件交付平台 Platform One，因一家 AI 公司发现中国科技企业编写的代码嵌入该平台基础设施中。五角大楼称此举为计划性升级，但消息人士向路透社透露实为直接应对中国代码发现。Platform One 是军方程序员构建、测试和部署应用的共享工作间。 此次限制凸显美中技术竞争中软件供应链风险升级，五角大楼主要持续交付管道——用于向作战系统推送代码——竟含外源代码。Platform One 托管 Iron Bank（国防部强化容器镜像库，超 1000 个经审核镜像）和 Party Bus（CI/CD 管道），任何妥协均可级联影响多个国防项目。事件表明开源与第三方依赖即便在物理隔离的军事环境中也能形成攻击面。 路透社称中国代码来自多家中国科技巨头，但未披露具体公司名。Booz Allen Hamilton（博思艾伦·汉密尔顿）协助设计开发 Platform One，使其成为联邦政府首个企业级 DevSecOps 服务。空军未公布恢复完全访问的时间表，亦不清楚中国代码是蓄意植入还是通过合法开源依赖进入。五角大楼将封锁称为计划性升级，与消息人士描述的紧急响应形成对比。

rss · Reuters \(English\) · 12月11日 07:51

**背景**: Platform One 于 2019 年推出，作为空军企业级 DevSecOps 平台，基于 Kubernetes 和 GitLab 实现跨密级软件交付自动化。它集成 Iron Bank（经 DISA 批准的容器镜像库，为国防部强化超 1000 个厂商及开源镜像）和 Party Bus（CI/CD 管道，自动化构建、测试、部署流程）。该平台旨在将授权运营（ATO）流程从数年压缩至数周。此前的供应链事件——如 2020 年 SolarWinds 入侵和 2021 年 Log4j 漏洞——已促使五角大楼加强对关键基础设施中第三方代码的审查。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://docs-ironbank.dso.mil/">Iron Bank - IRON BANK</a></li>
<li><a href="https://p1.dso.mil/resources/iron-bank">Resource Center | Platform One</a></li>

</ul>
</details>

**标签**: `#US-China relations`, `#technology security`, `#US military`, `#software supply chain`, `#geopolitics`

---

<a id="item-11"></a>
## [加迪·艾森科特在国会投票后成为以色列新总理](https://www.bbc.com/zhongwen/articles/cq1k9y90we1ro/simp#1) ⭐️ 8.0/10

前军方首长加迪·艾森科特于 2026 年 12 月 11 日宣誓就任以色列总理，此前其由右翼、极端正统派、中间派和左翼政党组成的联盟于 12 月 10 日在国会（Knesset（以色列国会））以 58 票通过信任投票，终结了本雅明·内塔尼亚胡近 30 年的统治。两个阿拉伯主导政党取得史无前例的 19 个议席并表态支持艾森科特，以色列总统艾萨克·赫尔佐格因此授予他组阁权。 这次权力更迭标志着以色列政治的重大转向：一个脆弱的多意识形态联盟取代了内塔尼亚胡长期的右翼执政，可能改变在巴勒斯坦问题、司法改革及对美关系上的政策走向。特朗普即时祝贺并邀请访问白宫显示美以关系依然紧密，但联盟内部矛盾可能限制其稳定性与政策连贯性。 就职数小时后，艾森科特主持首次内阁会议，承诺为所有以色列公民服务，不论其是否支持联盟伙伴。国会 120 个议席中，信任票以 58 票通过，优势微弱。总统赫尔佐格依据法律赋予的广泛裁量权，选择艾森科特而非最大党领袖组阁。Axios（新闻网站）报导特朗普邀请艾森科特访问白宫，但日期尚未确定。

rss · BBC中文 · 12月11日 23:43

**背景**: 本雅明·内塔尼亚胡自 1996 年起大部分时间担任总理，至 2026 年成为以色列任职最久的领导人。国会（Knesset）是以色列一院制议会，共 120 席，政府通常经大选后联盟谈判组建。2026 年 9 月大选未产生明确多数，导致长达六周的组阁谈判。阿拉伯主导政党历来极少加入联盟，但此次两党合获 19 席并支持艾森科特，属历史性转变。艾森科特曾于 2015 至 2019 年担任以色列国防军（IDF（以色列国防军））参谋长。

**标签**: `#Israel`, `#Middle East`, `#Politics`, `#Netanyahu`, `#Geopolitics`

---

<a id="item-12"></a>
## [副总理张国清接任上海市委书记 陈吉宁落马后不到两周](https://www.bbc.com/zhongwen/articles/cx30g211574zo/simp#4) ⭐️ 8.0/10

2026 年 11 月 24 日上海市委书记陈吉宁被宣布落马后，不到两周的 12 月 7 日，中国官方任命国务院副总理张国清兼任上海市委书记。这一安排发生在中共二十一大召开不足一年前，由在任副总理兼任地方一把手在过去几十年极为罕见。 这次任命既显示中央对上海这一经济中心在二十一大前稳定局面的紧迫性，也被视为为张国清——一位有军工背景、多次善后经验的“收拾残局”老手——盖上“干净政治印章”，为其晋升政治局常委会甚至常务副总理铺路。专家认为除非确定入常，否则不会冒险安排副总理兼任地方主官。 张国清 1964 年生，出身军工系统，2013 年才转入政坛，先后在重庆、天津、辽宁任职，多次在前任落马后接手：薄熙来事件后到重庆、孙政才落马时在重庆、天津和辽宁主要领导被撤换后均赴任。加州大学圣迭戈分校（UC San Diego）教授史宗瀚指出，上一次副总理兼任市委书记是张春桥；前中情局（CIA）分析师克里斯托弗·约翰逊表示两点结论：一、张国清已获“干净政治印章”，二、除非入常否则不会如此安排，引用 2012 年张德江赴重庆后入常先例。张现分管工信部和国资委。

rss · BBC中文 · 12月11日 17:13

**背景**: 中共二十一大预计于 2027 年底召开，将敲定下一代核心领导层。十八大以来，中央多次派遣高层善后：2012 年薄熙来落马后张德江兼任重庆书记，2020 年疫情期间孙春兰主持湖北工作。2025 年二十届五中全会强调全面从严治党，使高层人事安排更敏感。张国清分管工信部和国资委，处于习近平推动的产业升级与技术自立核心领域。

**标签**: `#Chinese politics`, `#Shanghai`, `#Zhang Guoqing`, `#leadership reshuffle`, `#21st Party Congress`

---

<a id="item-13"></a>
## [BBC 调查国企岗位买卖骗局 毕业生被骗 23 万元](https://www.bbc.com/zhongwen/articles/cw808928xgxjo/simp#1) ⭐️ 8.0/10

BBC 中文于 2026 年 12 月 10 日发布调查报道，揭露天津 24 岁毕业生小晒（化名）的父母向高端就业中介支付 23 万元人民币，为其在中食（天津）物产集团有限公司（下称中食物产）谋得一份国企职位。BBC 耗时一年调查发现，数千名毕业生在类似招募过程中蒙受上亿元损失，中介声称利用人脉关系帮求职者进入国有企业（国企）并收取高额费用。 该报道揭露中国国企招聘体系存在系统性腐败，正值青年失业率居高不下、稳定「铁饭碗」竞争激烈之际。调查显示绝望家庭被游走法律灰色地带的中介剥削，可能涉及向国企官员行贿，破坏了择优录用原则，动摇公众对国家机构的信任。 小晒入职中食物产位于天津摩天大楼 39 楼的办公室，仅获简单工作介绍后被要求自行摸索，他回忆：「有人简单跟我介绍了一下工作内容，之后就让我自己摸索了。」其父母认为花费 23 万元（约合 3.4 万美元）为儿子前途值得。BBC 之眼记者娜塔莉娅·左和马一调查发现，此类骗局跨区域运作，中介兜售进国企「捷径」。报道指出，若中介确向国企支付费用换取职位，属违法行为。

rss · BBC中文 · 12月11日 15:13

**背景**: 中国国企长期被视为提供职业保障、福利优厚、社会地位高的「铁饭碗」。自 1990 年代末国企改革导致大规模下岗后，剩余国企岗位竞争日益白热化。青年失业率在 2023-2024 年创历史新高，仅 2023 年就有 1158 万毕业生入市。招聘腐败案件屡见报端，包括 2021 年中铁原高管因卖官鬻职获刑案。BBC 此次调查为制度化卖岗网络提供新证据。

**标签**: `#中国就业`, `#国企腐败`, `#调查报道`, `#铁饭碗`, `#招聘舞弊`

---

<a id="item-14"></a>
## [德国二战后首个极右翼州政府宣誓就职](https://www.bbc.com/zhongwen/articles/cxq6ep023944o/simp#1) ⭐️ 8.0/10

2026 年 12 月 9 日，德国东部萨克森—安哈特州（Saxony-Anhalt）议会以 44 票选出另类选择党（AfD，德国另类选择党）领导人乌尔里希·西格蒙德（Ulrich Siegmund）出任州总理，其中包括五名非本党议员的支持。这是自第二次世界大战以来，极右翼政党首次掌控德国地方政府。总理弗里德里希·默茨（Friedrich Merz）警告这是该国的“深刻转折点”。 另类选择党（AfD）在萨克森—安哈特州的突破打破了战后将极右翼政党排除在德国行政权力之外的共识，可能使其在州级乃至联邦级参政变得常态化。马格德堡聚集超过 1500 名抗议者，主流政客警告极端主义，显示社会撕裂加深，并可能鼓舞欧洲其他右翼民粹运动。AfD 联合主席爱丽丝·魏德尔（Alice Weidel）明确将胜利视为通往全国执政的垫脚石，称该党“当然”能在联邦层面胜选。 西格蒙德在州议会获得 44 票，在五名非本党议员协助下超过了 41 票的绝对多数门槛。宣誓就职时，部分议员退场、另一些人背对新州总理，大厅内甚至响起火警声。西格蒙德在投票前对 BBC 表示：“没有人需要害怕。恰恰相反……我们有一个分裂的国家——这是我必须承认的现实，我觉得很遗憾——但作为（州总理）我会尝试克服这种分裂。”总理默茨回应称：“我们的国家很强大，我们的自由民主很强大。”

rss · BBC中文 · 12月10日 09:43

**背景**: 另类选择党（AfD）成立于 2013 年，初为欧洲怀疑主义政党，后在比约恩·赫克（Björn Höcke）等人推动下转向民族主义与反移民立场，其图林根州与萨克森—安哈特州支部被联邦宪法保护局（BfV，德国联邦宪法保护局）列为右翼极端主义观察对象。二战后德国长期维持“防火墙”（Brandmauer）原则，主流政党拒绝与 AfD 组阁合作。萨克森—安哈特州位于前东德地区，人口约 210 万，因经济差距与统一后不满，AfD 支持率长期较高。2026 年州选举导致议会碎片化，传统阵营无法在无 AfD 票源下组建多数联盟。

**标签**: `#Germany`, `#far-right politics`, `#European politics`, `#World War II`, `#state government`

---

<a id="item-15"></a>
## [赖清德宣布十年行动方案 推动台湾千亿美元投资](https://news.google.com/rss/articles/CBMia0FVX3lxTE1HSDRvNGZwTTNvcTFJOG1XQ1pOa3k2WE1QWWJQbExLdzM5WDM4VUFCQW1QdERacWNDSWJVdnlZYldSbjlmU1l1bGg5aUxXXzN2Z2JyU1NiRDZpZURfa1JOaUlJUlFJbEpjcS1Z?oc=5) ⭐️ 8.0/10

台湾领导人赖清德宣布一项十年行动方案，目标是在十年内带动台湾千亿美元投资。该消息由《联合早报》报道。

rss · 联合早报 · 12月11日 17:26

**背景**: 赖清德于 2024 年 5 月就任台湾地区领导人，推行“和平四大支柱”政策，同时深化美台防务与经贸合作。台湾经济高度依赖半导体出口，台积电（台湾积体电路制造股份有限公司）占全球先进制程产能逾 90%。2016 年蔡英文上台后两岸官方联系中断，大陆加大军事施压与经贸限制。此前民进党当局推动的“五加二创新产业”计划成效有限，此次千亿美元方案被视为新版产业政策。

**标签**: `#台湾`, `#赖清德`, `#经济政策`, `#两岸关系`, `#投资计划`

---

<a id="item-16"></a>
## [荷兰寻求欧盟盟友共同反对美国 MATCH 法案维护阿斯麦对华销售](https://news.google.com/rss/articles/CBMia0FVX3lxTE5JbDlIa0NKUDNjMjFIMkh3NzAwYmhaaTRLanNTNURhTmZvZEFqWV9adHpER0pPdkpCYURJUDhpU0YydFZVNkNIWjFyamJIUnhJdUdJLTZmcDE3ZnFnUjI2M3cwdEhKa3dTQ2I0?oc=5) ⭐️ 8.0/10

据彭博社 12 月 10 日报道，荷兰正争取欧盟委员会、法国、德国等欧洲盟友支持，共同反对美国国会预计在未来几天通过的《硬件技术管制多边协调法案》（MATCH Act）。一旦生效，该法案将迫使荷兰等盟友在 150 天内与美国对半导体制造设备的出口管制保持一致，进一步限制阿斯麦（ASML，荷兰光刻机巨头）向中国销售先进光刻设备。荷兰财政大臣海宁（Eelco Heinen）12 月 10 日表示，其同事正在美国阐述荷兰立场，他本人也将向欧洲伙伴协调统一行动。 《硬件技术管制多边协调法案》（MATCH Act）将在法律层面强制荷兰、日本等盟友在 150 天内采纳美国级别的出口管制，标志着美国遏制中国获取先进半导体技术的力度显著升级，可能导致西方科技联盟出现裂痕。阿斯麦（ASML）垄断极紫外光刻（EUV，极紫外光刻）系统——唯一能生产 7 纳米及以下先进芯片的设备——其销售政策直接决定中国芯片产业的发展上限，同时也是欧洲市值最高公司的核心收入来源。荷兰的抵制反映出欧洲战略自主与美国单边主义的分歧加大，现有限制已使阿斯麦损失约 15%-20%的中国市场收入。 《硬件技术管制多边协调法案》（MATCH Act，参议院 S.4281/众议院 H.R.8170）于 2026 年 4 月由参议员皮特·里克茨（Pete Ricketts）和迈克尔·鲍姆加特纳（Michael Baumgartner）跨党派联合提出，专门针对极紫外光刻（EUV）和先进深紫外光刻（DUV）等「卡脖子」半导体制造设备。早在 2026 年 11 月 27 日，荷兰首相斯霍夫（Dick Schoof）即宣布政府将抵制美国施压，理由是相关条规威胁欧洲市值最高企业。当前游说行动正值美国国会「跛脚鸭」会期，新国会将于 2027 年 1 月就职，双方均感时间紧迫。

rss · 联合早报 · 12月11日 11:00

**背景**: 自 2022 年 10 月起，美国利用外国直接产品规则（FDPR，Foreign Direct Product Rule）将管辖权延伸至含美国技术的外国产品，对华实施分阶段收紧的先进半导体设备出口管制。阿斯麦（ASML）总部位于荷兰费尔德霍芬，是全球唯一极紫外光刻（EUV，使用 13.5 纳米波长光源）系统供应商，掌握最先进逻辑芯片和存储芯片制造的关键产能。荷兰 2023 年曾抵制美国施压，但最终同意限制最先进浸没式深紫外光刻（DUV）和 EUV 设备对华出口，保留老款 DUV 机型销售许可。《硬件技术管制多边协调法案》（MATCH Act）将把这些限制固化为具有法律约束力的多边义务，剥夺荷兰自主决定出口许可的裁量权。中国则通过国家支持实体投入数十亿美元研发替代光刻路径，加速国产 EUV 技术突破以应对封锁。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.zerohedge.com/ai/netherlands-seeks-block-us-bill-restricting-chinas-access-chipmaking-tools">Netherlands Seeks To Block US Bill Restricting China &#x27;s Access To...</a></li>
<li><a href="https://www.asml.com/en/products/euv-lithography-systems">EUV lithography systems – Products | ASML</a></li>
<li><a href="https://en.wikipedia.org/wiki/EUV_lithography">EUV lithography - Wikipedia</a></li>

</ul>
</details>

**标签**: `#ASML`, `#semiconductor`, `#US-China relations`, `#Netherlands`, `#export controls`

---

<a id="item-17"></a>
## [美联储再加息 25 基点 特朗普批沃勒不愿推动降息](https://news.google.com/rss/articles/CBMia0FVX3lxTE9Xc3FCMVpOS2ZBVC1FaTR6Y2hIdnc4dmc2UlRpTU9JTC00dDV0T3o2Ym5vWXJNY2xUN1huVkJ4N0JSRW44T2UzTGFkaE1QY0RyMDZHSHU5ekhsanZOLXpzZGw5VEloQXZuZk5F?oc=5) ⭐️ 8.0/10

美联储（Federal Reserve）于 2026 年 12 月 9 日以 12 票赞成、零票反对全票通过，将联邦基金利率上调 25 个基点，这是继 9 月首次加息后今年第二次加息。美联储官员预计 2027 年还将再加息 50 个基点，暗示明年可能再加息两到三次，凸显决策者遏制通胀的迫切性。美国当选总统特朗普（Donald Trump）公开批评美联储理事沃勒（Christopher Waller）不愿大力推动降息，显示政治层面对货币政策的施压加剧。 此次加息收紧全球美元流动性，给人民币汇率带来贬值压力，并压缩中国货币政策实施国内刺激的空间。更高的美联储利率将推高中资企业美元债的偿债成本，并可能引发亚洲市场资金外流。特朗普的批评增加了政治不确定性，可能削弱美联储独立性，使抗通胀进程更加复杂。 美联储理事沃勒在会后新闻发布会上表示：「通胀水平依然过高，损害民众福祉」，尽管他承认美国经济依然强劲且劳动力市场保持稳定。随决定发布的点阵图显示，官员预期终端利率将高于先前预测，2027 年可能再加息两到三次。特朗普在社交媒体发文敦促立即降息，主张经济需要刺激而非收紧。

rss · 联合早报 · 12月10日 23:51

**背景**: 美联储于 2026 年 9 月启动本轮紧缩周期，首次加息 25 个基点，旨在应对持续高于 2%目标的通胀。此后金融环境虽已收紧，但核心通胀尤其是服务业通胀依然顽固。美联储的双重使命要求在充分就业与物价稳定间取得平衡，而劳动力市场表现出超预期韧性，失业率维持在历史低位附近。特朗普首任期内即曾干预货币政策，打破常规，其再度施压重燃对央行独立性的担忧。

**标签**: `#美联储`, `#加息`, `#货币政策`, `#特朗普`, `#中美经贸`

---

<a id="item-18"></a>
## [英伟达（NVIDIA）CEO 黄仁勋在国会听证会面临刑事疏忽指控](https://techcrunch.com/2026/12/11/jensen-huang-had-another-bad-day-in-congress/) ⭐️ 7.0/10

2026 年 12 月 11 日，英伟达（NVIDIA）CEO 黄仁勋在众议院情报委员会的机密听证会上就芯片流向中国问题作证。德克萨斯州共和党众议员帕特·法伦（Pat Fallon）向记者表示，他无法判断这是「犯罪活动还是难以置信的疏忽」，同州共和党众议员丹·克伦肖（Dan Crenshaw）则称听证后「并未减少担忧」。据《华尔街日报》报道，议员们借英伟达「超速（Megaspeed）」芯片转移问题，启动对特朗普政府商务部管理出口管制的更广泛调查。 听证会标志着国会对半导体出口执法的审查升级，若疏忽被证实，英伟达（NVIDIA）可能面临刑事责任。对商务部工业与安全局（BIS）的广泛调查可能导致更严格的许可要求和合规强制令，波及整个 AI 芯片供应链。这发生在美中科技竞争加剧之际，英伟达 H100 和 H20 芯片自 2022 年以来已成为出口限制政策的焦点。 据 Axios 于 12 月 10 日报道，英伟达（NVIDIA）提交了迄今最详细的防转移方案，拟保留对提供给区域云服务商的最新 AI 系统的所有权并实施追踪。议员们据报对此不买账，调查范围已从英伟达扩大至商务部的出口管制管理。听证会属机密性质，具体技术细节未对外披露。

rss · TechCrunch · 12月11日 23:59

**背景**: 自 2022 年 8 月拜登政府对英伟达（NVIDIA）A100 和 H100 芯片实施对华许可证要求起，出口管制经历多轮收紧，包括 2025 年 4 月的 H20 限制。商务部工业与安全局（BIS）管理实体清单和出口管理条例（EAR），含外国直接产品规则（FDPR），将美国管辖权延伸至使用美国技术的外国产品。BIS 于 2025 年 5 月发布防止先进计算集成电路转移的行业指导，要求全生命周期最终用途监控。2025 年底至 2026 年的报道显示，受限英伟达 GPU 仍通过中间国走私入华。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.axios.com/2026/12/10/nvidia-jensen-huang-congress-chip-diversion">Nvidia CEO Jensen Huang unveils new chip security measures in ...</a></li>
<li><a href="https://www.bis.gov/media/documents/si-counter-diversion-industry-guidance-may-13-2025.pdf">4. Industry Guidance to Prevent Diversion of Advanced ...</a></li>
<li><a href="https://www.nytimes.com/2025/04/15/technology/nvidia-h20-chip-china-restrictions.html">Nvidia Says U.S. Will Restrict Sales of More of Its A.I. Chips to China ...</a></li>

</ul>
</details>

**标签**: `#NVIDIA`, `#Jensen Huang`, `#US Congress`, `#Semiconductors`, `#US-China Relations`

---

<a id="item-19"></a>
## [阿联酋被指施压联合国调查员 涉苏丹走私武器](https://www.theguardian.com/global-development/2026/dec/10/united-arab-emirates-uae-lana-nusseibeh-bully-united-nations-arms-smuggled-sudan) ⭐️ 7.0/10

《卫报》于 2026 年 12 月 10 日报道，阿联酋官员施压联合国调查一名独立专家，该专家记录了从阿联酋飞往乍得的可疑航班，这些航班运载武器用于苏丹冲突。卫报看到的文件显示，阿联酋官员敦促联合国针对整理该走私路线数据的调查员展开调查。这一争议正值阿联酋外交官拉娜·努赛贝竞选联合国领导职位之际。 这些指控削弱了阿联酋竞选联合国领导职位的可信度，同时暴露了潜在违反联合国对苏丹武器禁运的行为。如果属实，对独立调查员的施压将构成对联合国监督机制的干涉，可能损害该组织事实调查程序的完整性。此案也凸显了外国介入持续助长苏丹毁灭性内战的现状。 该独立专家整理了飞行数据，显示从阿联酋飞往乍得的可疑飞机活动，据报武器随后被转运至苏丹冲突地区。阿联酋官员正式敦促联合国调查这名专家，而非处理武器走私证据。卫报独家获得的内部文件为这些施压指控提供了主要证据。

rss · The Guardian - World · 12月10日 14:00

**背景**: 苏丹自 2023 年 4 月起陷入苏丹武装部队与快速支援部队之间的残酷内战，造成全球最严重的人道主义危机之一。联合国自 2004 年起对达尔富尔实施武器禁运，近年扩展至全苏丹，但多国被指违反禁运。阿联酋自诩为人道主义捐助国，同时面临支持快速支援部队的指控。拉娜·努赛贝自 2013 年起担任阿联酋常驻联合国代表，被视为联合国高级职位的主要候选人。

**标签**: `#UAE`, `#UN`, `#Sudan`, `#arms smuggling`, `#investigative journalism`

---

<a id="item-20"></a>
## [华为预警终端业务未来两年或遇暂时困难](https://36kr.com/newsflashes/4108905168914185?f=rss) ⭐️ 7.0/10

华为轮值董事长徐直军于 2026 年 12 月 12 日表示，受存储芯片大幅涨价及全球消费需求低迷影响，华为终端业务在明后两年可能面临暂时困难。他提出将 AI 与终端深度结合、打造精品，以提升鸿蒙终端的智能化竞争力与智能化体验领先优势。 这一来自华为高层的预警显示，终端业务作为支撑公司万亿元营收目标的关键支柱，将在未来两年承受存储成本上升与消费疲软的双重压力。华为转向 AI 与鸿蒙深度融合的策略，体现了其在美制裁限制先进制程芯片获取的背景下，通过软硬协同构建差异化竞争力的必然选择，将深刻影响产业链上下游及国产操作系统生态演进。 徐直军透露，鸿蒙终端设备数已突破 1 亿台，昇腾 AI 芯片发货量超百万片，且华为全年收入有望超万亿元人民币。他强调「终端是 AI 的载体」，华为将聚焦精品战略，通过 AI 与鸿蒙融合巩固智能体验领先地位。

rss · 36氪 · 12月12日 15:30

**背景**: 华为终端业务涵盖手机、平板、穿戴等品类，自 2023 年在中国市场份额超越苹果后成为核心营收引擎。自 2019 年美国实施出口管制切断 5G 芯片与先进制程产能供应以来，华为被迫转向麒麟 9000S 等国产芯片与鸿蒙 OS 自主生态。鸿蒙设备数于 2024 年初破亿，昇腾 AI 算力系列成为华为云与 AI 战略基石。2024-2025 年存储芯片涨价源于 AI 服务器需求拉动的全球内存周期上行，直接推高终端硬件成本。

**标签**: `#华为`, `#徐直军`, `#终端业务`, `#鸿蒙`, `#AI`, `#存储涨价`, `#消费低迷`

---

<a id="item-21"></a>
## [美国在马杜罗被捕后向委内瑞拉运送超 5 亿美元现金](https://www.theguardian.com/us-news/2026/dec/11/venezuela-maduro-oil-cash-shipment-billions) ⭐️ 7.0/10

美国政府在 2026 年 7 月至 9 月期间向委内瑞拉中央银行运送了超过 5 亿美元现金，此前因总统尼古拉斯·马杜罗（Nicolás Maduro）于 1 月被捕，美国接管了该国石油收入。知情人士透露，现金以托盘形式装载飞机运输。特朗普政府自 1 月绑架事件以来已接管了几乎所有委内瑞拉石油销售的财务管理。 这笔前所未有的现金运输标志着美国对委内瑞拉主权和金融体系干预的重大升级，12 名众议院民主党议员质疑控制委内瑞拉国家财产的法律授权。此举可能为美国管理被没收外国资产树立先例，并影响围绕主权金融控制的国际规范。因安排的法律依据不明确，在委内瑞拉运营的石油公司面临法律和民事风险。 现金运输总额超过 5 亿美元，具体发生在 2026 年 7 月至 9 月。2026 年早些时候，由肖恩·卡斯滕（Sean Casten）众议员领衔的 12 名众议院民主党人警告石油公司，特朗普政府未向国会或公众充分解释其依据美国或国际法主张的法律授权。此次行动紧随 2026 年 1 月马杜罗被捕，美国随即夺取了委内瑞拉石油收入流的控制权。

rss · The Guardian - World · 12月11日 20:00

**背景**: 自 2019 年以来，委内瑞拉一直处于美国制裁之下，特朗普政府曾承认反对派领袖胡安·瓜伊多（Juan Guaidó）为临时总统，随后调整策略。2026 年 1 月马杜罗被捕标志着戏剧性升级，使美国能直接控制委内瑞拉国家石油公司（PDVSA，Petróleos de Venezuela, S.A.）的石油出口收入。此前美国政策冻结委内瑞拉海外资产，但这笔现金回流代表了主动财务管理的新阶段。此类资产控制的法律框架仍有争议，批评者认为这违反了国际主权豁免原则。

**标签**: `#US-Venezuela relations`, `#oil revenue`, `#geopolitics`, `#financial intervention`, `#Maduro`

---

<a id="item-22"></a>
## [加拿大启动首个海外间谍机构以实现战略自主](https://www.theguardian.com/world/2026/dec/10/canada-launches-first-foreign-spy-agency) ⭐️ 7.0/10

2026 年 12 月 10 日，加拿大总理马克·卡尼（Mark Carney）宣布创建该国首个海外情报机构，相当于英国的军情六处（MI6）或美国的中央情报局（CIA），填补加拿大作为唯一没有自主海外间谍机构的七国集团（G7）成员的空白。新机构将初期隶属于现有的加拿大安全情报局（CSIS），专注于海外外交、经济和地缘政治情报收集，并获得 11 月预算拨款的 60 亿加元（约 42 亿美元）为期十年的资金支持。 此举标志着加拿大外交政策的历史性转向，旨在减少数十年来对美国情报的依赖——此前特朗普总统曾威胁吞并加拿大，白宫据报考虑将加拿大踢出“五眼联盟”（Five Eyes）。通过建立独立的海外收集能力，加拿大寻求成为更有价值的“五眼联盟”和北约（NATO）贡献者，同时保障其北极主权和经济利益免受日益增长的地缘政治威胁。 卡尼宣称：「主权不仅要求我们能自给自足、自供能源、自卫国防，我们还必须能自行获取情报」，将情报定位为国家韧性的关键工具。防务分析师罗杰·希尔顿（Roger Hilton，Globsec 研究员兼蒙特利尔全球安全研究所高级研究员）表示，此举将使加拿大成为「更有价值的贡献者」，利用其外交部网络和「庞大的技术与数字资源」。新战略还要求加拿大安全情报局（CSIS）在北极建立永久驻地。

rss · The Guardian - World · 12月11日 04:12

**背景**: 数十年来，加拿大通过「五眼联盟」（美国、英国、加拿大、澳大利亚、新西兰）依赖美国庞大的情报体系，而其国内机构加拿大安全情报局（CSIS）在海外人力情报收集上受法律限制。2026 年 11 月发布的「北极星」外交政策审查——20 年来首次重大更新——在特朗普第二次就职带来吞并言论和防务合作威胁后，明确以「更大战略自主」为目标。60 亿加元的拨款显示了填补能力缺口的持续财政承诺。

**标签**: `#Canada`, `#intelligence`, `#geopolitics`, `#Five Eyes`, `#foreign policy`

---

<a id="item-23"></a>
## [英国寻求特朗普支持为贫困国家达成重大债务协议](https://www.theguardian.com/world/2026/dec/12/uk-seeks-trump-backing-for-major-debt-deal-for-poorer-countries) ⭐️ 7.0/10

本周英国财政部高级官员前往华盛顿特区，游说特朗普政府支持一项面向贫困国家的重大债务减免协议，该协议由前首相戈登·布朗（Gordon Brown）主导制定，旨在为英国 2027 年二十国集团（G20）主席国任期铺路。此次访问旨在在美国就任 G20 主席国前争取美国支持。 美国支持对任何全球债务倡议至关重要，因为美国在国际货币基金组织（IMF）和世界银行（World Bank）拥有否决权且是最大股东。若缺乏特朗普政府支持，英国 2027 年 G20 债务议程可能停滞，影响数十个面临债务困境的低收入国家。 曾于 2007 至 2010 年担任英国首相的戈登·布朗目前担任全球金融特使（据称向安迪·伯纳姆汇报），财政部代表团的华盛顿之行凸显了为使新任美国政府与多边债务框架对齐所需的外交努力。报道未披露具体金额或受惠国家名单。

rss · The Guardian - World · 12月13日 01:00

**背景**: 英国将于 2027 年接任二十国集团（G20）主席国，获得设定财经议程的权力。戈登·布朗此前担任财相和首相时大力推动债务减免，包括 2005 年格伦尼格尔斯 G8 峰会对重债穷国的债务取消。特朗普政府历来对多边承诺持怀疑态度，使得早期接触显得至关重要。中国作为许多发展中国家最大双边债权国，也是任何 G20 债务协议的关键参与方。

**标签**: `#international finance`, `#debt relief`, `#G20`, `#UK-US relations`, `#global governance`

---

<a id="item-24"></a>
## [朝鲜威胁将日本导弹部署地列为战略武器打击目标](https://news.google.com/rss/articles/CBMi2AFBVV95cUxOeG1KZWNZd3hVMUV4Rkd0cTQ2bFdVV0xMNmFwbFNucC1NZldGaERYbmFfRDNnVHZCYjh3ZlJFWVV5dm80RndldEs3Um5neGpuQlJVMkFfVmxvWllFZWlFMGp6anV3M1E3SVBwMjB6MWhxWkhqUmhwWlBNc3dIZjRHSGloNVhXWFVsYVYyTDVKb0lsSGpkMzhtNHhxaDJybm1kdVVMYUthcGY3R3Nfc0ZYTkNTQjZUTHFUZDRBd1NUWmRybnUxVXdaeVN2SHpKaW0tSVEyWTlfcHY?oc=5) ⭐️ 7.0/10

12 月 13 日，朝鲜官方媒体朝中社（KCNA）报道，朝鲜劳动党高级官员金正植警告，部署远程打击武器的日本自卫队基地将成为朝鲜战略武器的打击目标。此警告发布前一日（12 月 12 日），日本在北海道的陆上自卫队基地部署了远程导弹系统，使其成为日本第二个具备对地反击能力的基地。 这一升级标志着朝鲜直接威胁针对日本领土，以回应东京不断扩大的反击能力，增加了东北亚误判的风险。日本在北海道的部署使导弹覆盖朝鲜领土，而平壤明确的打击威胁可能引发涉及韩国和美国的地区军备竞赛。 金正植表示，日本在北海道部署高速滑翔弹「威胁地区和平与安全」，朝鲜「别无选择，只能将日本自卫队远程攻击武器部署地指定为主要打击目标」。中国《环球时报》报道北京对日本导弹部署表示「高度关切」，共同社确认北海道基地于 12 月 12 日投入运作。

rss · Reuters \(English\) · 12月13日 05:33

**背景**: 日本于 2022 年 12 月修订《国家安全保障战略》，正式获得反击能力，放弃了专守防卫的单一防卫姿态。北海道部署继九州基地首个系统之后，属于到 2027 年部署 1000 枚远程导弹计划的一部分。自 2022 年以来朝鲜已进行逾 100 次导弹试射，包括可达美国本土的洲际弹道导弹，而日本境内驻扎约 54000 名美军人员。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.globaltimes.cn/page/202612/1376059.shtml">China voices deep concern over Japan ’s latest missile deployment ...</a></li>
<li><a href="https://english.kyodonews.net/articles/-/94188">Surface-to-surface counterstrike missile system deployed to 2nd...</a></li>

</ul>
</details>

**标签**: `#North Korea`, `#Japan`, `#missile deployments`, `#regional security`, `#Northeast Asia`

---

<a id="item-25"></a>
## [也门胡塞武装声称袭击吉达港和沙特输油管道](https://news.google.com/rss/articles/CBMiswFBVV95cUxPZEg1YVNyOFJfMjJSbEZFaHZtb2JLV0txOFUxVFFHOGNKR1cwemt4ZjBCWWt5d1hTaEtkcHlUZUxzQTZMc3FzOWE1b0FGaTBSS1RHSXplSzU0VGhCTkxmd1lFTzBmZGpEanlVbXlFQkhxRWZTWjNRdEJSY0t0QndnMUNtckY5d0haUGptVnV3cWdCYTBWQ2FZb0E0M3Myb2NOaXFiTFdobC01Mm1nNThQeFBQNA?oc=5) ⭐️ 7.0/10

2026 年 12 月 13 日，也门胡塞武装声称对沙特阿拉伯的吉达港和一条输油管道发动了袭击，据路透社报道。这一声称标志着红海冲突显著升级，胡塞武装表示打击了沙特主要能源基础设施。此前在 2026 年 12 月 11 日，胡塞武装曾威胁要求撤离吉达港和利雅得金融区塔楼，称将实施军事行动。 胡塞武装声称袭击吉达港——这一关键红海航运枢纽——以及沙特石油基础设施，威胁到中国等主要经济体依赖的全球能源供应和海上贸易路线。吉达港处理沙特石油出口的很大一部分，任何中断都可能推高全球油价，影响中国能源安全。这一升级也考验沙特防空能力，以及自 2014 年以来也门内战持续背景下的更广泛地区稳定。 据相关报道，自上个月宣布封锁沙特航运以来，胡塞武装声称已袭击八艘与沙特阿拉伯有关的船只。路透社于 2026 年 12 月 11 日报道，胡塞武装要求立即撤离吉达港和利雅得金融区塔楼，称将实施计划中的军事行动。与伊朗结盟的胡塞武装自 2014 年将国际承认的也门政府赶出萨那以来，一直在与其作战。

rss · Reuters \(English\) · 12月13日 04:54

**背景**: 也门内战始于 2014 年，当时与伊朗结盟的扎伊迪派什叶派反叛组织胡塞武装夺取首都萨那，推翻了国际承认的政府。自 2015 年以来，沙特领导的联盟军事干预支持也门政府，使冲突演变为地区代理人战争。胡塞武装越来越多地使用无人机和导弹袭击沙特基础设施，包括石油设施和机场。红海成为热点，自 2023 年底以来胡塞武装对商业航运的袭击扰乱全球贸易路线，引发国际海军行动。

**标签**: `#Yemen`, `#Houthis`, `#Saudi Arabia`, `#oil`, `#Red Sea`, `#shipping`, `#geopolitics`

---


---

**本期模型运行状态：正常** ｜ 主通道 `nvidia/nemotron-3-ultra-550b-a55b:free` 承担 100%，自动切换 10 次。

模型用量：`openai:nvidia/nemotron-3-ultra-550b-a55b:free` 1712k，`openai:deepseek-flash` 1k（合计 1713k tokens）。