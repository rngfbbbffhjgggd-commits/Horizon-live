---
layout: default
title: "Horizon Summary: 2026-12-16 (ZH)"
date: 2026-12-16
lang: zh
---

> 从 615 条内容中筛选出 25 条重要资讯。

---

1. [关键 Windows NemesIIS 漏洞遭大规模主动利用](#item-1) ⭐️ 8.0/10
2. [AfD（选择党）的齐格蒙德成为二战以来德国首位极右翼州总理](#item-2) ⭐️ 8.0/10
3. [俄乌启动 2022 年以来最大规模囚犯交换](#item-3) ⭐️ 8.0/10
4. [特朗普与习近平在 G20 会晤 贸易休战临近到期](#item-4) ⭐️ 8.0/10
5. [液化天然气油轮在霍尔木兹海峡遇袭，伊朗称两艘油轮触雷](#item-5) ⭐️ 8.0/10
6. [朝鲜修订核武建设计划 将日本列为打击目标](#item-6) ⭐️ 8.0/10
7. [纽约市成为美国第二个禁止个性化定价的城市](#item-7) ⭐️ 8.0/10
8. [海光信息在 HAIC 2026 发布深算四号 DCU-4G 支持 MXFP4/NVFP4](#item-8) ⭐️ 8.0/10
9. [中国 11 月经济数据全面放缓 生产消费投资均不及预期](#item-9) ⭐️ 8.0/10
10. [中国总理李强将于 1 月访英 系 2015 年来最高层级访问](#item-10) ⭐️ 8.0/10
11. [习近平在 G20 峰会：扩大互利合作解决贸易不平衡](#item-11) ⭐️ 8.0/10
12. [甘肃 5.8 级地震致 62 死 大雪与土坯房加剧灾情](#item-12) ⭐️ 8.0/10
13. [MetLife 确认 11 月网络攻击导致数据泄露](#item-13) ⭐️ 7.0/10
14. [摩洛哥任命首任驻以色列大使以深化关系](#item-14) ⭐️ 7.0/10
15. [印度煤矿爆炸后救援队争分夺秒营救至少 50 名被困矿工](#item-15) ⭐️ 7.0/10
16. [卢特尼克将责任归咎于拜登，美国参议员审查其中国芯片记录 - 路透社](#item-16) ⭐️ 7.0/10
17. [特斯拉辅助驾驶技术获欧盟关键批准，为电动车竞争增添助力 - 路透社](#item-17) ⭐️ 7.0/10
18. [联合国调查称俄罗斯对乌克兰儿童的“灌输”违反国际法 - 路透社](#item-18) ⭐️ 7.0/10
19. [京东向德国 CECONOMY 发起公开退市收购要约，每股作价 4.60 欧元](#item-19) ⭐️ 7.0/10
20. [比亚迪辅助驾驶车型保有量超 441 万辆](#item-20) ⭐️ 7.0/10
21. [共和党议员敦促特朗普政府扩大对中国获取美国芯片的限制 - 路透社](#item-21) ⭐️ 7.0/10
22. [中国高管邵从 Lettall 辞职，此前数日美国就英伟达芯片提起起诉 - 路透社](#item-22) ⭐️ 7.0/10
23. [欧盟外交政策负责人访问以色列，认为有机会改善关系 - 路透社](#item-23) ⭐️ 7.0/10
24. [法国竞争监管机构因 Meta 滥用在线广告市场支配地位对其罚款 2.75 亿欧元 - 路透社](#item-24) ⭐️ 7.0/10
25. [沙特表示，OPEC+将在安全问题解决后设定产量配额 - 路透社](#item-25) ⭐️ 7.0/10

---

<a id="item-1"></a>
## [关键 Windows NemesIIS 漏洞遭大规模主动利用](https://arstechnica.com/security/2026/12/one-of-the-most-critical-windows-vulnerabilities-ever-keeps-getting-hammered/) ⭐️ 8.0/10

NemesIIS 漏洞（CVE（通用漏洞披露）-2026-142748）允许未经身份验证的攻击者在微软 IIS（Internet Information Services，微软互联网信息服务）Web 服务器上远程执行代码，CVSS（通用漏洞评分系统）严重性评分高达 9.8 分（满分 10 分）。Huntress 遥测数据显示，漏洞公开披露不足 24 小时内即有超过 2,200 台主机遭到主动利用，CrowdStrike 确认受害跨越多个行业和地区。微软于 12 月 10 日发布带外补丁，修复在 NemesIIS 攻击分析中发现的另一 IIS 漏洞 CVE-2026-105519。 IIS（Internet Information Services，微软互联网信息服务）是 Windows Server 2016 至 2025 所有版本的内置 Web 服务器，在企业环境中大规模部署，导致攻击面极大。CVSS（通用漏洞评分系统）9.8 评分意味着该漏洞可在无需身份验证和用户交互的情况下远程利用，对机密性、完整性和可用性造成完全破坏。跨行业、跨地域的大规模主动利用表明，尚未打补丁的组织面临即时的失陷、数据窃取和横向移动风险。 Qualys 建议采取三步响应：立即应用补丁、重启受影响的 IIS（Internet Information Services，微软互联网信息服务）服务、搜寻 Web Shell 并轮换被窃取的机器密钥。利用代码专门针对在 web.config 中使用 ASP.NET（Active Server Pages.NET）Forms 认证并配置基于配置的访问限制的应用程序。GreyNoise 正在追踪同时针对 IIS 和 Exchange 服务器的威胁行为者 IP，提供实时利用情报。

rss · Ars Technica · 12月15日 05:38

**背景**: Internet Information Services（IIS，互联网信息服务）自 Windows NT 4.0 起即为微软原生 Web 服务器平台，随每个 Windows Server 版本内置。NemesIIS 缺陷位于运行在 IIS 上的服务端 Web 应用框架 ASP.NET（Active Server Pages.NET）中，是该平台历史上最严重的漏洞之一。微软 12 月 10 日针对 CVE-2026-105519（CVSS 8.1）发布的带外补丁，源于 NemesIIS 事件响应期间收集的威胁情报。2020 年 1 月曾发生类似的关键 IIS 漏洞，披露数小时内即被用于攻陷 NSA（美国国家安全局）和 GitHub 基础设施。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.kaseya.com/blog/nemes-iis-cve-2026-142748-active-exploitation-of-iis-servers-running-asp-net/">NemesIIS ( CVE - 2026 - 142748 ): patch and clean up IIS | Kaseya</a></li>
<li><a href="https://viz.greynoise.io/articles/9a21fe84-83f8-4a15-a4b1-30baa011bce6">NemesIIS ( CVE - 2026 - 142748 ) Tracker | GreyNoise Visualizer</a></li>

</ul>
</details>

**标签**: `#Windows`, `#vulnerability`, `#cybersecurity`, `#exploitation`, `#NemesIIS`

---

<a id="item-2"></a>
## [AfD（选择党）的齐格蒙德成为二战以来德国首位极右翼州总理](https://www.theguardian.com/world/2026/dec/15/afd-state-leader-office-mass-deportations) ⭐️ 8.0/10

2026 年 12 月 15 日，AfD（选择党）的乌尔里希·齐格蒙德在马格德堡的萨克森-安哈尔特州议会宣誓就任州总理，成为二战以来德国首位极右翼州级领导人。他在就职演说中宣布将立即设立专门办公室负责大规模驱逐无证移民，并强制要求庇护申请者从事强制劳动。 这标志着 AfD（选择党）取得历史性突破——该党因涉嫌极端主义被国内情报机关监控，如今其移民政策从反对派言论转变为州一级的行政权力行使。设立驱逐办公室和强制劳动计划将考验德国联邦及欧盟法律对州权力的界限，可能引发法律挑战，并影响整个欧盟的移民政策辩论。 齐格蒙德声称其 9 月的微弱选举胜利反映了&\#x27;自 1990 年德国统一以来未见的变革渴望&\#x27;。《卫报》12 月 8 日报道指齐格蒙德掩盖极端主义议程，9 月 6 日出口民调显示其险胜。路透社以&\#x27;德国新极右翼州总理公布&quot;再移民&quot;办公室计划&\#x27;为标题报道此事。

rss · The Guardian - World · 12月15日 22:46

**背景**: AfD（选择党）成立于 2013 年，从欧洲怀疑论政党成长为德国第二大反对党，在萨克森-安哈尔特等东部州支持率最高。德国联邦宪法保护局（BfV）将包括萨克森-安哈尔特在内的多个州 AfD 分支列为&\#x27;疑似极端主义&\#x27;组织，可实施监控。该州约 210 万人口，自 1990 年以来一直由基民盟（CDU）领导的联盟执政，AfD 夺得州总理打破 36 年格局。德国联邦制下各州掌握警务和融合政策，但驱逐决定需联邦协调，且须遵守欧盟庇护法和《欧洲人权公约》。

**标签**: `#Germany`, `#AfD`, `#far-right`, `#migration`, `#European politics`

---

<a id="item-3"></a>
## [俄乌启动 2022 年以来最大规模囚犯交换](https://www.theguardian.com/world/2026/dec/15/russia-ukraine-prisoner-exchange) ⭐️ 8.0/10

俄罗斯和乌克兰于 2026 年 12 月 15 日启动自 2022 年全面入侵以来最大规模囚犯交换，预计两天内交换超过 3,400 名囚犯。唐纳德·特朗普（Donald Trump）在上周与弗拉基米尔·普京（Vladimir Putin）和弗拉基米尔·泽连斯基（Volodymyr Zelenskyy）通话后宣布该协议，双方各释放 1,702 名囚犯。 这是特朗普斡旋的和平谈判迄今唯一的具体成果，标志着这场持续近四年的冲突中罕见的外交突破。超过 3,400 人将返回家园，人道主义影响重大，这可能预示着双方在停火条款上进一步谈判的意愿。 据美联社（AP News）报道，交换预计在白俄罗斯进行；路透社（Reuters）报道初期在白俄罗斯各交换 500 名囚犯。总计 3,404 名囚犯（双方各 1,702 名）使这成为入侵以来最大单次交换，远超以往通常仅涉及数百人的交换规模。

rss · The Guardian - World · 12月15日 21:55

**背景**: 自 2022 年 2 月 24 日俄罗斯全面入侵乌克兰以来，囚犯交换虽定期发生但通常每次仅涉及数百人，由土耳其、沙特阿拉伯和阿联酋等国斡旋。此前最后一次大规模交换发生在 2024 年初，约交换 230 名囚犯。特朗普的直接介入标志着美国外交方式的转变，拜登政府此前虽军事支持乌克兰但未直接谈判囚犯交换。战争已造成数十万伤亡和数百万人流离失所，使此类人道主义举动尤为重要。

**标签**: `#Russia-Ukraine war`, `#prisoner exchange`, `#diplomacy`, `#Trump`, `#geopolitics`

---

<a id="item-4"></a>
## [特朗普与习近平在 G20 会晤 贸易休战临近到期](https://news.google.com/rss/articles/CBMipgFBVV95cUxQZGNEU0pmYTFPc3FTZWR4Z1JLbkE2dzVreHFucUY3SlRXSWw3UjdYbDZHUDVTa0hvbXNTcjBPRlFZTklsWTkzZ3pJS2Zhb21LQ0trQnpkVUdCUGNjOUFvNmNSd3BZelZnX2w5c3o4Zy1VZkllcEU5WmRRTS01dldhdGJveC1rWTNEUk1jN1NnV0Q5ajVOU2MxNThHZmZsT2RCeWw0aUZn?oc=5) ⭐️ 8.0/10

美国总统特朗普与中国国家主席习近平于 2026 年 12 月 15 日在迈阿密举行的二十国集团（G20）峰会期间进行今年第四次、也是最后一次会晤，正值双边贸易休战协议即将到期之际。共和党在中期选举中惨败导致特朗普政治资本大减，削弱了其对北京的谈判筹码。尽管两人今年多次会面展示私人友好关系，但关税、关键矿产及台湾问题等核心分歧仍未解决，脆弱的稳定面临考验。 会晤结果将直接影响全球贸易流向与科技供应链，因全球最大两个经济体若让休战协议失效而不续签，可能重回关税升级轨道。英伟达（Nvidia）芯片被指在出口管制下仍走私入华的“间谍丑闻”引发美国国会两党施压，推动出台新管制规则，恐进一步限制中国获取先进半导体。一旦谈判破裂，跨国企业、金融市场及夹缝中的盟友国家将首当其冲受损。 这是 2026 年特朗普与习近平的第四次会晤，地点为迈阿密 G20 峰会，贸易休战协议即将到期。共和党中期选举惨败削弱了特朗普谈判政治资本。英伟达芯片走私指控引发美国两党要求强硬对华政策，并推出新出口管制规定。双方仍在关税税率、关键矿产供应链及台湾问题上存在分歧，目前未宣布实质性突破。

rss · Reuters \(English\) · 12月15日 20:49

**背景**: 美中贸易战始于 2018 年，双方对数千亿美元商品加征关税，重创全球供应链。2020 年 1 月签署的“第一阶段协议”仅带来部分休战，绝大多数关税保留至今。自 2022 年起，拜登政府及随后的特朗普政府扩大对先进半导体及设备的出口管制，旨在遏制中国军事技术发展。G20 峰会历来是双方元首外交主舞台，2019 年大阪会晤与 2022 年巴厘岛会晤均曾带来短暂关系缓和。

**标签**: `#US-China relations`, `#trade`, `#G20`, `#geopolitics`, `#economy`

---

<a id="item-5"></a>
## [液化天然气油轮在霍尔木兹海峡遇袭，伊朗称两艘油轮触雷](https://news.google.com/rss/articles/CBMiwAFBVV95cUxORWl1N0M2VkUxQVdnNVY0cWt2bjZXUjRXTDhwM25FTmRaaWVWQmVaTHNTdWpzQjdMM0ZnRTdfYVg4SlgtZ3ZmdHMxRVltQm03dGlNdEtqLVRwdF83V0hpbklXZ2NGYnU0NGtWdDhUcmFPMVNSOFhuTkozbWtPR3Noc1k4c2hlclZxWkVsZFBYX1h5WmRrdTdnejB5RlN0QkNCVUl6ZFpKdFcxbm1KX1FvUjY0WFljcFU4ZVYxcEJqcXI?oc=5) ⭐️ 8.0/10

12 月 14 日，一艘出港的液化天然气（LNG）油轮在霍尔木兹海峡遭不明飞行物击中，导致机舱起火，英国海上贸易行动办公室（UKMTO）证实了这一消息。伊朗伊斯兰革命卫队（IRGC）海军声称，两艘油轮在同一水域触雷起火。这一事件标志着这一关键能源咽喉的海上安全威胁显著升级。 霍尔木兹海峡承担全球约 20%的石油消费量和大量液化天然气运输，任何中断都直接威胁全球能源安全。作为世界最大能源进口国，中国对此走廊的供应中断尤为脆弱。该事件还增加了伊朗与在该地区行动的西方海军力量发生更广泛军事对抗的风险。 UKMTO 报告称，12 月 14 日 LNG 油轮遭「不明飞行物」击中，而伊朗革命卫队海军声称两艘油轮在夜间触雷。相关路透社报道显示，伊朗称自 12 月 13 日周日凌晨以来已有五艘油轮触雷。另一份路透社报道称，伊朗下达命令旨在打破其所谓的「美国海上封锁」。受影响船只的确切数量和袭击性质在伊朗和西方消息源之间仍存在争议。

rss · Reuters \(English\) · 12月15日 21:41

**背景**: 霍尔木兹海峡是伊朗和阿曼之间宽 39 公里的水道，是全球最关键的石油运输咽喉，2023 年日均约 2100 万桶石油通过此处。自美国 2018 年退出 2015 年《伊核协议》（JCPOA）并重新制裁伊朗石油出口以来，紧张局势升级。伊朗曾威胁若其出口被封锁将关闭海峡，西方情报机构将 2019 年和 2021 年的多起油轮袭击归咎于伊朗。当前事件发生在伊朗官员数月来关于抵抗所谓「美国海上封锁」的强硬言论之后。

**标签**: `#World News`, `#Energy`, `#Geopolitics`, `#Middle East`, `#Shipping`

---

<a id="item-6"></a>
## [朝鲜修订核武建设计划 将日本列为打击目标](https://news.google.com/rss/articles/CBMivwFBVV95cUxNd2U4aGhUSVlhMGt0YV9uVmhCRGp0TTRqaEhsZThqUEJYUXloSnhMZGREU0ZOTlkybmVkOG1WV2VTVnBfWkI4VUt5d0d3bFJkd1dwWVF2NTJlejNROUM0YnI3QTdNWTBUQzZzcndjcllVOUtpOWNiNnF0NDVfQWFtbjRuUDAwU3BpbFdMTS0wRkN0cFZqRTV1T1VFcC1ScnBJV01RYnlBWHZYNTVhTi1RaFZoNEJtUExKbTk5WjZNUQ?oc=5) ⭐️ 8.0/10

12 月 15 日，朝鲜官方媒体朝中社（KCNA）援引执政党官员消息称，朝鲜计划修订核武建设目标，以应对美、韩、日三国日益增长的军事威胁。该官员明确警告日本已使自己成为朝鲜核力量的「重要目标」。 这是朝鲜首次在官方声明中明确将日本列为核打击目标，大幅升级东北亚地区安全张力。此举直接挑战自 2023 年戴维营峰会以来强化的美日韩三边安全合作框架。 朝中社报道援引朝鲜劳动党官员表态但未公开姓名，消息以首尔为数据线于 12 月 15 日发布。朝鲜未披露修订后核武建设的具体时间表或技术细节。

rss · Reuters \(English\) · 12月15日 12:06

**背景**: 朝鲜自 2006 年以来已进行六次核试验，持续研发可打击美国本土的洲际弹道导弹。日本驻有横须贺、嘉手纳等美军核心基地，岸田文雄政府自 2022 年起大幅增防费。2023 年 8 月拜登主持的戴维营峰会将美日韩三边安全协调制度化。

**标签**: `#North Korea`, `#nuclear weapons`, `#Japan`, `#regional security`, `#geopolitics`

---

<a id="item-7"></a>
## [纽约市成为美国第二个禁止个性化定价的城市](https://news.google.com/rss/articles/CBMirgFBVV95cUxQTnRIQ1poc0t1WDNuekFVUVVBX0xWSmx3aTBlbGNfZVo3YlBHOEp6NzJNS25WNXJBM3JYSEZLT3FaTVJyLVBLaDZzbFU3MlAzT19lWENSMFJwUXlmVjFJY3Rxb3h3a2E5M3JSZ3htblVBdHhDeTNfeVNaVFowTVZkV3pmYnhKRHdaSmxXaUNPMEVpUk9hb0VZX1NNX0JXUUhnaWR6ZGZZTlVpZlhVWnc?oc=5) ⭐️ 8.0/10

纽约市的个性化定价禁令于 2026 年 12 月 14 日星期一正式生效，使其成为继西雅图后美国第二个禁止企业利用个人数据向不同消费者收取不同价格的城市。该立法名为《第 891 号议案》，由市议会议长朱莉·梅宁提出，市长佐赫兰·夸梅·马姆达尼对此表示庆祝。 该禁令针对日益严重的算法价格歧视（常被称为「监控定价」），即企业利用浏览历史、种族等个人数据从个别消费者身上榨取最大利润。作为全球金融和科技中心，纽约市的监管先例可能影响州级和联邦政策，并迫使在全国运营的平台修改其定价算法。 法律禁止企业利用包括浏览历史和种族在内的个人信息来确定商品和服务价格，禁令将于 2027 年生效。市长马姆达尼表示该法建立了「针对监控定价的全面新保护」，议长梅宁作为法案发起人主导了立法工作。

rss · Reuters \(English\) · 12月15日 18:01

**背景**: 个性化定价（又称动态定价或监控定价）随 AI 和大数据分析普及而扩张，企业可根据详细消费者画像实时调整价格。西雅图于 2026 年较早时候通过美国首个城市级禁令，多个州正考虑类似立法。中国自 2021 年起也打击「大数据杀熟」，监管机构因平台向老客户收取更高价格而处以罚款。

**标签**: `#consumer protection`, `#algorithmic regulation`, `#personalized pricing`, `#tech policy`, `#New York City`

---

<a id="item-8"></a>
## [海光信息在 HAIC 2026 发布深算四号 DCU-4G 支持 MXFP4/NVFP4](https://36kr.com/newsflashes/4113409743291913?f=rss) ⭐️ 8.0/10

2026 年 12 月 15 日，在北京举行的光合组织 2026 人工智能创新大会（HAIC 2026）上，海光信息正式发布新一代加速芯片深算四号（DCU-4G）。该芯片延续对 FP16 及 FP8 计算能力的原生支持，同时新增 MXFP4（微缩浮点 4 位）和 NVFP4（NVIDIA 浮点 4 位）计算能力，面向前沿大模型训练、高通量推理及多智能体协作场景，整体 AI 计算性能实现大幅提升。 深算四号（DCU-4G）的发布是中国半导体自主可控进程的关键里程碑，基于该 GPU 打造的新一代超节点综合性能有望对标国际主流旗舰级超节点产品。通过支持 MXFP4 和 NVFP4 等微缩 FP4 格式——这些格式亦获 NVIDIA Blackwell 和 AMD 支持——海光缩小了国产硬件在大语言模型训练与推理精度效率上的差距。这一进展直接支撑中国在持续的美国高端 GPU 出口管制下构建自主 AI 基础设施。 财联社 12 月 8 日独家报道称，基于 DCU-4G 打造的超节点综合性能有望对标国际主流旗舰级超节点，海光信息方面表示以公开报道为准，具体产品规格及性能参数尚待正式发布。技术预览显示，该芯片搭配第二代 Scale-up 交换芯片 HySwitch 2.0，单芯片支持 192 卡互联，性能较上一代提升约 2 倍。海光的&quot;CPU + DCU&quot;双芯战略将深算四号定位为其数据中心产品组合的新一代 AI 算力核心。

rss · 36氪 · 12月15日 19:36

**背景**: 海光信息（688041.SH）源于 2016 年与 AMD 的合资项目，获得 Zen CPU 与 Vega/GCN GPU 知识产权授权，从而为中国市场开发 x86 CPU 和 GPGPU 级 DCU 加速器。2019 年 AMD 被列入美国实体清单后，海光独立延续 CPU 与 DCU 产品线研发。深算系列——从 DCU-1 到 DCU-3——已部署于国内超算中心与云平台，每一代均提升 FP16/FP8 吞吐与 Scale-up 互联能力。DCU-4G 是海光首款支持微缩 FP4 格式的加速器，顺应万亿参数模型向 4 位精度演进的行业趋势。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cls.cn/detail/2555849">独家｜海光信息本月将发布国产高端GPU深算四号 超节点性能或对标国际...</a></li>
<li><a href="https://mirrorfrog.com/docs/cards/others/hygon-dcu-4/">海光 深算四号 DCU (Hygon DCU 4) | AI 算力卡百科 | 252 款 AI 芯片...</a></li>
<li><a href="https://github.com/Yufeng98/AI-datacenter/blob/main/research/hygon-dcu/investigations/hw-architecture.md">AI-datacenter/research/hygon-dcu/investigations/hw ... - GitHub</a></li>

</ul>
</details>

**标签**: `#国产芯片`, `#GPU`, `#海光信息`, `#AI加速器`, `#半导体`

---

<a id="item-9"></a>
## [中国 11 月经济数据全面放缓 生产消费投资均不及预期](https://news.google.com/rss/articles/CBMia0FVX3lxTFBGbkY4RUhIUlpaT3lrMDFYellRNWZXWEh1dGstNG9sREx2QTJsbEJIejZfdzZTMlktdmdJbjVfY2Y0d21sRXhNSlM3LVJld1NvOFdEc0x3TnNiaW5MbHUwcTNWZi1TRUNMVG9n?oc=5) ⭐️ 8.0/10

中国国家统计局于 12 月 15 日发布的 11 月经济数据显示，规模以上工业增加值同比连续两个月下降，社会消费品零售总额同比仅微升，固定资产投资均不及市场预期。前 11 个月民间投资大幅下降 12.1%，房地产开发投资重挫 22.1%，但出口保持强劲增长。 生产、消费、投资三大指标全面逊于预期，显示内需疲软已难以靠出口强劲增长完全对冲，增加北京在 2027 年加码刺激政策的压力。房地产开发投资暴跌 22.1%、民间投资下降 12.1%，凸显房地产板块拖累与企业信心不足对整体复苏的持续制约。 11 月制造业 PMI（采购经理指数）为 49.4，连续第二个月处于收缩区间，但生产指数回升至 50.5 重回扩张。高技术制造业 PMI 录得 50.9、装备制造业 50.3，消费品行业 49.3、高耗能行业 47.5，行业分化格局持续。

rss · 联合早报 · 12月15日 22:01

**背景**: 中国经济自 2022 年起经历从房地产与基建驱动向高技术与消费驱动的转型。2021 年恒大违约引发的房地产危机导致投资长期低迷，青年失业率高企与家庭资产负债表受损抑制消费。当局自 2024 年底起推出降息、超长期特别国债、大规模设备更新等增量政策，但 11 月数据显示这些措施尚未带来内需持续复苏。

**标签**: `#中国经济`, `#宏观数据`, `#工业生产`, `#消费`, `#投资`

---

<a id="item-10"></a>
## [中国总理李强将于 1 月访英 系 2015 年来最高层级访问](https://news.google.com/rss/articles/CBMia0FVX3lxTE9uQThzNi0wcEN0SHR4cXB6UWZTbXA2NTY4and2VDU1eDJhZFMzSzBPUm9qeFBMVC1xZHhxbVVabS1wXzh6Ry1TWHYtYnVfYkpocWJmY3k4M1BQeXBDU1Nwazl1bFJ6S3JvbXln?oc=5) ⭐️ 8.0/10

中国总理李强将于 2027 年 1 月访问英国（UK），成为自 2015 年国家主席习近平访英以来访英的中国最高层级官员。此前英国首相安迪·伯纳姆（Andy Burnham）在迈阿密举行的二十国集团峰会（G20）期间首次会晤习近平，双方均释放出希望建立更稳定中英关系的信号。据透露，查理三世国王将在李强访英期间邀请其前往苏格兰的巴尔莫勒尔城堡（Balmoral Castle）会面。 此访标志着中英关系在经历香港、人权及安全担忧等多年紧张后可能迎来重启，双边贸易额已超过 1000 亿英镑。作为十多年来首位访英的中国总理，李强的行程有望在金融、生物技术、再生能源和人工智能（AI）等双方领导人明确点名的领域带来新投资。此次互动也将考验英国能否在不损害与美国安全同盟关系的前提下深化对华经贸合作，美国仍对中国在科技和军事领域的扩张保持高度警惕。 中英贸易额目前超过 1000 亿英镑，中国是英国最大贸易伙伴之一。伯纳姆邀请习近平出席 2027 年在曼彻斯特举行的 G20 峰会，习近平则强调金融、生物技术、再生能源和人工智能（AI）领域的合作机遇。英国对中国电动车征收关税的态度比欧盟（EU）更为审慎，显示其寻求独立政策空间。伯纳姆在迈阿密 G20 峰会上与习近平会晤，是其就任首相后的首次中英领导人会面。

rss · 联合早报 · 12月15日 13:35

**背景**: 中英关系自 2015 年戴维·卡梅伦（David Cameron）执政时期的「黄金时代」以来起伏不定，当时习近平对英国进行国事访问并与卡梅伦共饮啤酒。2020 年后因香港国安法、新疆人权指控及英国将华为排除在 5G 网络外等问题，关系显著恶化。前首相基尔·斯塔默爵士（Sir Keir Starmer）于 2026 年稍早访问北京试图稳定经贸关系，但台湾问题、间谍指控和技术转移等结构性分歧仍未化解。英国脱欧后的贸易战略加强了印太伙伴关系，而中国则寻求外资和技术以提振放缓的国内经济增长。

**标签**: `#中国外交`, `#中英关系`, `#李强`, `#国际政治`, `#高层互访`

---

<a id="item-11"></a>
## [习近平在 G20 峰会：扩大互利合作解决贸易不平衡](https://news.google.com/rss/articles/CBMia0FVX3lxTE5EZVRpbU9ZOHVCMUZqeTFEa2U4amVoeWFERzB2ZWNZZEN6R0ZkM25XbU9rendrNU82LXNQcmtBbmdqWEQ0N1pVMlZtbkNqNloycFpoNTdGdXdpYlgtbWNyZEZFVEJDTGdFd3Y4?oc=5) ⭐️ 8.0/10

中国国家主席习近平于 12 月 14 日（当地时间）在美国迈阿密举行的二十国集团（G20）领导人峰会上发表题为《建设合作伙伴关系，促进世界经济增长》的讲话，强调保护主义保护不出新产业、新就业和竞争力。他指出，处理贸易不平衡的正确办法不是人为限制贸易往来，而是扩大互利合作，推动贸易向上平衡、向优发展。 这一表态正值中美、中欧贸易摩擦升级之际，美国和欧盟以贸易不平衡为由实施关税和贸易限制。习近平明确反对保护主义、主张扩大合作，既勾勒出中国应对贸易争端的外交路径，也试图在潜在贸易战升级前占据叙事高地。欧盟贸易委员谢夫乔维奇（Maros Sefcovic）称此为重要政治信号，显示欧洲决策层高度关注。 习近平在讲话中警告：&quot;保护主义保护不出新产业、新就业，也保护不出竞争力&quot;，呼吁推动贸易&quot;向上平衡、向优发展&quot;。欧盟贸易委员谢夫乔维奇受访时表示，习近平提出&quot;贸易不平衡&quot;是重要政治信号。新华社报道强调，二十国集团发挥着世界经济稳定器和全球增长动力源的作用。

rss · 联合早报 · 12月15日 07:13

**背景**: 迈阿密 G20 峰会召开之际，全球贸易碎片化加剧：美国维持对华 301 条款关税，欧盟 2024 年对中国电动车征收临时反补贴税。中国长期反对单边保护主义，主张以世界贸易组织（WTO）为核心的多边贸易体制改革。2023 年新德里峰会和 2024 年里约峰会虽达成反保护主义共识但缺乏执行机制。2023 年中美贸易顺差达 3610 亿美元，欧盟对华贸易逆差达 2910 亿欧元，推高了贸易再平衡的政治压力。

**标签**: `#China`, `#trade policy`, `#Xi Jinping`, `#economy`, `#international relations`

---

<a id="item-12"></a>
## [甘肃 5.8 级地震致 62 死 大雪与土坯房加剧灾情](http://www.infzm.com/contents/347320) ⭐️ 8.0/10

2026 年 12 月 14 日 5 时 13 分，甘肃省白银市会宁县老君坡镇发生 5.8 级地震，震源深度 10 公里。截至当日 17 时 20 分，地震已造成甘肃 60 人、宁夏 2 人共 62 人遇难，142 人受伤（其中危重 12 人）。连续三天大雪导致积雪 7-8 厘米，当地以土坯房为主的村庄房屋大面积倒塌，救援车辆因道路塌陷难以进入。 此次灾害凸显了浅源地震（震源深度 10 公里）、脆弱土坯房结构与黄土高原严寒冬季条件的致命叠加。据甘肃省应急管理厅统计，6380 间房屋倒损，留守村庄以老年人为主，年轻人外出务工，震发于清晨 5 时导致逃生极其困难。地震预警在震后才送达，暴露偏远山区预警覆盖的短板。 谢家岔村村医任斌表示：「我们村里几乎 90%的房子全塌了」，柳家岔村道路多处塌陷需铲车修路，救援车无法进入。中国地质大学（北京）教授徐锡伟指出，5.8 级属中等强度地震，但伤亡较重与发震时间、土坯房结构及地形有关。积雪封路致使重症伤员无法转运兰州，滞留会宁县医院。

rss · 南方周末 · 12月15日 02:56

**背景**: 会宁县位于陇中黄土高原丘陵沟壑区，海拔 1400-2200 米，2020 年整县脱贫摘帽但交通不便、自然条件严酷。老君坡镇辖 13 个行政村、21075 人（2025 年数据），村民主靠种植玉米、洋芋、胡麻、荞麦及养殖为生，房屋多为数十年前用土砖、木梁建造的土坯房。黄土高原地质易发滑坡，浅源地震（深度小于 70 公里）能量衰减小破坏力强，土坯房抗拉抗剪能力弱，极难抵御横向地震力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.sciencedirect.com/science/article/abs/pii/S221242092400548X">Seismic vulnerability assessment of urban areas made of adobe ...</a></li>
<li><a href="https://www.etvbharat.com/en/bharat/venezuela-quake-explained-why-earthquake-depth-matters-as-much-as-magnitude-enn26062503841">Venezuela Quake Explained: Why Earthquake Depth Matters As...</a></li>
<li><a href="https://www.wikiwand.com/en/articles/Loess_Plateau">Loess Plateau - Wikiwand</a></li>

</ul>
</details>

**社区讨论**: 素材未提供社区评论。

**标签**: `#earthquake`, `#Gansu`, `#disaster`, `#China`, `#rescue`

---

<a id="item-13"></a>
## [MetLife 确认 11 月网络攻击导致数据泄露](https://techcrunch.com/2026/12/15/metlife-confirms-data-breach-after-november-cyberattack/) ⭐️ 7.0/10

MetLife 于 2026 年 12 月 15 日向美国 SEC（证券交易委员会）提交文件，确认其美国团体福利门户在 11 月 18 日的网络攻击中被盗取信息。该门户服务于管理医疗、牙科及其他保险覆盖的美国客户，但具体被盗数据类型和受影响人数尚未披露。 此次泄露涉及拥有超过 1 亿全球客户的公司，并加入了近期针对 Athene、AJ Bell、Hargreaves Lansdown 和 Principal Financial 等金融服务公司的攻击浪潮。以速度换隐蔽性的 AI（人工智能）黑客工具泛滥，使攻击者能在防御者反应前实施抓取式数据窃取。 MetLife 表示攻击未影响其向客户提供福利的能力。Athene 周一披露利用 AI 黑客工具窃取了「大量个人」的个人信息。Principal Financial 仍在从上周的网络攻击中恢复，该攻击阻止部分客户在线访问退休账户，而 Allstate 已面临数周的内部技术故障。

rss · TechCrunch · 12月15日 22:28

**背景**: MetLife 是在 40 多个国家运营、拥有超过 1 亿全球客户的保险和福利提供商。2026 年金融服务业面临升级的网络攻击，AI 驱动工具降低了利用漏洞的门槛。SEC（美国证券交易委员会）法规要求上市公司在认定重大网络安全事件后四个工作日内披露。

**标签**: `#cybersecurity`, `#data breach`, `#financial services`, `#MetLife`, `#consumer protection`

---

<a id="item-14"></a>
## [摩洛哥任命首任驻以色列大使以深化关系](https://www.theguardian.com/world/2026/dec/14/morocco-appoints-first-israel-ambassador) ⭐️ 7.0/10

摩洛哥国王穆罕默德六世于周一任命齐内卜·本塔希拉（Zineb Bentahila）为该国首任驻以色列大使，摩洛哥王室宣布了这一消息。此举被视为两国关系正常化后深化外交关系的具体一步，距以色列新政府宣誓就职仅数日。以色列总理加迪·艾森科特（Gadi Eisenkot）周四就职，他本人是摩洛哥犹太移民之子，称这是“对所有以色列公民、尤其是对摩洛哥有渊源者而言的激动人心的事件”。

rss · The Guardian - World · 12月15日 06:54

**背景**: 摩洛哥与以色列此前已实现关系正常化，此次任命是两国关系进一步走近的又一步。以色列新政府于周四宣誓就职，总理艾森科特出身摩洛哥犹太移民家庭。

**标签**: `#Morocco`, `#Israel`, `#diplomacy`, `#Middle East`, `#foreign relations`

---

<a id="item-15"></a>
## [印度煤矿爆炸后救援队争分夺秒营救至少 50 名被困矿工](https://www.theguardian.com/world/2026/dec/15/india-coalmine-explosion-miners-trapped-chinakuri-mine) ⭐️ 7.0/10

印度东部奇纳库里煤矿发生爆炸，造成至少 50 名矿工被困、1 人死亡。截至周二，爆炸发生已超过 40 小时，救援人员仍在充满有毒气体的深井巷道中艰难推进。负责救援的官员向路透社表示，井下危险状况、通风设施受损以及清理巷道碎石的困难都阻碍了救援。

rss · The Guardian - World · 12月15日 22:29

**背景**: 据路透社报道，被困矿工的家属与警方发生了冲突。

**标签**: `#India`, `#mining disaster`, `#coal mine explosion`, `#rescue operation`, `#industrial accident`

---

<a id="item-16"></a>
## [卢特尼克将责任归咎于拜登，美国参议员审查其中国芯片记录 - 路透社](https://news.google.com/rss/articles/CBMiugFBVV95cUxPZ1A4TUZyTldtMHJnQ2UwNDB1Z240OE9TQ0p3V1NadlNSeXhUdmpidElfc0pIdVBxZUVSWDdyTFQwbGNRZXVEMU5qSENPdGN6Zms4LURBT3B5YlNEV0lTSHltV0QtQlJra0N3WlhoTU5sOVlHc1dsR1BkY3p1Vm5welFGLWV2aGlGYzMyeXFvRjJiZDZmU0VSVVloOHZtSlBXV2RYRjNBUjFMQW9USnRKeUlqNWt4QTlzcHc?oc=5) ⭐️ 7.0/10

美国参议员在确认听证会上就霍华德·卢特尼克的中国半导体记录提出质询，卢特尼克则将责任推给拜登政府。

rss · Reuters \(English\) · 12月15日 19:28

**标签**: `#US-China relations`, `#semiconductors`, `#trade policy`, `#Lutnick`, `#Commerce Secretary`

---

<a id="item-17"></a>
## [特斯拉辅助驾驶技术获欧盟关键批准，为电动车竞争增添助力 - 路透社](https://news.google.com/rss/articles/CBMirAFBVV95cUxNNnpVa3NRMGN3OUJpOHpVZGZIWDFSWTc2RXlDLUJ5Njl0emMyTnNQUlJSSWpsT3VxNjdDemw1MWZYNldCRWxMZXRCeUp1eEpiQnRyUzZkcjREcnlZQ1dNOVZQb0owNmEyQV9EWDhQbmZNM09KQ2U1NnhBeEVvazh1dGZFSWMwNi0zcHFFQ3lYVDNvaTRJcEtYZHNtcGV3Ym9pQVU5MHRWZ1dUWWVn?oc=5) ⭐️ 7.0/10

特斯拉的辅助驾驶系统获得欧盟范围内的批准，欧盟成员国投票支持后，该系统可进入全部 27 个欧盟国家。该系统在美国以“Full Self-Driving \(Supervised\)”名义销售，在欧洲更名为 Tesla Assisted Driving。此前荷兰监管机构于 4 月给予临时批准，从临时批准到此次全欧盟批准历时八个月。

rss · Reuters \(English\) · 12月15日 22:52

**背景**: 意大利是第 12 个允许该系统的欧盟成员国，荷兰最先批准，其余十个国家认可了荷兰的批准。另有报道称，八个欧洲国家依据本国框架允许该驾驶辅助软件，而全欧盟部署取决于车辆技术委员会（Technical Committee on Motor Vehicles）的投票，该投票不早于 2026 年 12 月。

**标签**: `#Tesla`, `#EU regulation`, `#autonomous driving`, `#EV industry`, `#technology policy`

---

<a id="item-18"></a>
## [联合国调查称俄罗斯对乌克兰儿童的“灌输”违反国际法 - 路透社](https://news.google.com/rss/articles/CBMiuwFBVV95cUxOT3VlNUtIaTBveEVBcVlqVW1qVnRiVEI2a0pNQ3NEa3RZVWpsNzQyYWVaTVROVWxscV9hLXlrcGVGRFdMaVJLTVhROE1xRmxRWHdmNWVGaEhtdHE2SnRYbDd6T0t4OGwyOGxwN0kwWmlsMDBtUm9PRElWTUtVV3VpQm5yREgwWXRsWjZlTmwzMThBd1F5czRnX0dnWkZTemVxYnlJLVczVXRiY0FzdUpKZWY4Ym9LMy1GRzNF?oc=5) ⭐️ 7.0/10

联合国一项调查于周二得出结论，自 2022 年全面入侵以来，俄罗斯在占领的乌克兰境内强迫数十万乌克兰儿童进入其教育体系，违反了国际法。路透社自日内瓦报道了这一调查结果。

rss · Reuters \(English\) · 12月15日 21:21

**背景**: 英国外交部表示，欧安组织、联合国及其他独立机构的报告记录了俄罗斯在乌克兰违反国际人道法和人权法的行为。欧安组织专家指出，强迫转移和驱逐乌克兰儿童仍是记录在案的最严重违规行为之一；乌方官方记录显示，截至 2026 年 6 月，已有 20,610 名儿童被驱逐或强迫转移。

**标签**: `#Russia-Ukraine war`, `#international law`, `#UN investigation`, `#children&\#x27;s rights`, `#geopolitics`

---

<a id="item-19"></a>
## [京东向德国 CECONOMY 发起公开退市收购要约，每股作价 4.60 欧元](https://36kr.com/newsflashes/4113448966276866?f=rss) ⭐️ 7.0/10

京东集团公告，通过全资间接子公司 JINGDONG Holding Germany GmbH，向德国零售集团 CECONOMY AG 发起公开退市收购要约，以每股 4.60 欧元现金收购尚未持有的全部已发行流通股份。要约接受期为 2026 年 12 月 15 日至 2027 年 1 月 12 日，不设最低接纳门槛或其他要约条件，预计于 2027 年 1 月下半月完成交割。

rss · 36氪 · 12月15日 20:16

**背景**: CECONOMY 是欧洲消费电子产品零售商 MediaMarkt 及 Saturn 的母公司。据相关报道，京东此次要约以每股 4.60 欧元现金对价收购 CECONOMY 所有已发行及流通的不记名股份，并建立战略投资伙伴关系；该交易对 CECONOMY 的估值约 22 亿欧元，折合人民币超 180 亿元。

**标签**: `#京东`, `#跨境并购`, `#CECONOMY`, `#德国零售`, `#全球化扩张`

---

<a id="item-20"></a>
## [比亚迪辅助驾驶车型保有量超 441 万辆](https://36kr.com/newsflashes/4113429093811718?f=rss) ⭐️ 7.0/10

据比亚迪汽车消息，比亚迪辅助驾驶车型保有量已超过 441 万辆，其中 11 月销售 221,683 辆。该数据由 36 氪获悉并报道。

rss · 36氪 · 12月15日 19:56

**背景**: 此前比亚迪公布的辅助驾驶车型保有量呈持续增长：8 月 13 日公布的数据显示保有量超 352 万辆，天神之眼每天生成数据超 2.2 亿公里；更早的 5 月 15 日公布保有量超 299 万辆，日均数据产出 1.9 亿公里，该数据包含采用华为乾崑智驾方案的车型。另有报道称比亚迪辅助驾驶车型保有量突破 419 万辆，天神之眼每日数据生成超 2.6 亿公里。10 月比亚迪销售辅助驾驶车型 31.68 万辆。

**标签**: `#比亚迪`, `#辅助驾驶`, `#新能源汽车`, `#智能驾驶`, `#汽车产业`

---

<a id="item-21"></a>
## [共和党议员敦促特朗普政府扩大对中国获取美国芯片的限制 - 路透社](https://news.google.com/rss/articles/CBMiywFBVV95cUxOZUFaWkNyeVdmQXN5NFpRcmk3VUw3MDA0NHB2aDNJNEg4Wkd1OUJOaHdqYlVKSk1pSFczVGI3SjAzQkQ3UFd4S1g1ZHU2R0UybVo3NV9rbUFtOVVfZ3lJdE1jTFVHLWs5LUtYZjY4SGJnU1hlbGh3QVJKUlFwWk5KbEUyVDhVZTJaWlNqb1R1SEM0bUwzRWdRc09mTVJESDFEOXJzbUdKZ2VyNDZHQ1ZoWVc4Qmx5Tk85SThoYXY5UlJWMHZ5Mjlub21yOA?oc=5) ⭐️ 7.0/10

一名共和党议员敦促特朗普政府扩大对中国获取美国半导体技术的限制。路透社报道了这一消息。

rss · Reuters \(English\) · 12月15日 19:08

**标签**: `#US-China relations`, `#semiconductors`, `#technology policy`, `#trade restrictions`, `#geopolitics`

---

<a id="item-22"></a>
## [中国高管邵从 Lettall 辞职，此前数日美国就英伟达芯片提起起诉 - 路透社](https://news.google.com/rss/articles/CBMiwAFBVV95cUxNSEsyN2pKTHZFanljbnR5eXBhNDkwVmp4N09fbzFtTTVwNE1OSDVpMUJKRThEOVJ0d0swcVBxRVRaUnVMUkVUSTRHM0VkNS1RbDdnQVVidm1PTnlDUFIxWDZDVFRwVFduT1dtekN6ckRNWFozS1pTdHpyajFyRlN2RDNabE14VXI5VWJWNXlWdDg4R3pJWmZTRHFkUFF4QVlIWFdrUngxaGI0UGhPVDFfRWhrYWhhME9jSjJ4OHJnUU4?oc=5) ⭐️ 7.0/10

据路透社报道，一名姓邵的中国高管已从 Lettall 辞职，此前数日美国就涉嫌非法出口英伟达芯片对其提起起诉。相关报道称，这名被美国指控向中国走私英伟达芯片的商人已辞去其电子公司董事长职务，该公司为江苏 Lettall 电子股份有限公司。美国司法部指控他通过空壳公司，代表 Megaspeed International 及中国企业协调非法向中国运送英伟达芯片。路透社查阅的记录未能证实邵本人是否直接知晓这些交易，也未显示邵或 Megaspeed 违反美国出口管制向中国走私高端英伟达芯片。

rss · Reuters \(English\) · 12月15日 18:30

**背景**: 报道提到，这名被美国起诉的高管在将家族企业转向人工智能之前曾销售内衣。Megaspeed 曾与被起诉的这名中国高管撇清关系，但相关记录显示的情况与此存在出入。

**标签**: `#China-US relations`, `#semiconductors`, `#export controls`, `#tech industry`, `#corporate news`

---

<a id="item-23"></a>
## [欧盟外交政策负责人访问以色列，认为有机会改善关系 - 路透社](https://news.google.com/rss/articles/CBMivgFBVV95cUxORTU5UXJoRGtJRTktdkpEclJOTUdtXzJuVk5TRDNVQVJlOEdBcGhLSy1CZXBTUGJKWDNsazh0cGhqejBVcXN4OGZiN0l2OGRaeVJsTXd0aGdETVlkSnBSRnBWb3h2NUZzOVkwR1NEZFp6a0dFN3pwejNBZ3EyZlphWjZPZXBXUWhBU2ROMXB0XzRqNW55TUVDYkZVek1RV2dxaENNN2tLZ1RpSDNRQ0lBZkF4QzVsZTlGUVhub3VB?oc=5) ⭐️ 7.0/10

欧盟外交政策负责人卡娅·卡拉斯于 12 月 15 日（周二）访问耶路撒冷，表示看到了将欧盟与以色列关系置于新基础上的机会。此次访问发生在新任以色列总理加迪·艾森科特及其少数派联合政府上周宣誓就职数日之后。卡拉斯此行将会见以色列新任外长亚伊尔·拉皮德，此前欧盟成员国已支持重置与以色列的关系。

rss · Reuters \(English\) · 12月15日 19:32

**背景**: 以色列与欧盟在加沙和被占领的约旦河西岸问题上多年关系紧张，双方在新政府上台后均释放出重置关系的信号。

**标签**: `#World News`, `#Diplomacy`, `#EU`, `#Israel`, `#Middle East`

---

<a id="item-24"></a>
## [法国竞争监管机构因 Meta 滥用在线广告市场支配地位对其罚款 2.75 亿欧元 - 路透社](https://news.google.com/rss/articles/CBMiygFBVV95cUxOa1lHMGFHd0F2UlZJM25xaDFXcm5fVGZHMFc4ejM1dVFHTlFBS29hOG56bGhEVERGRlR1MnExV2htTUxMQWJWcmdDV0lIdE8ydmRKV29fSGRPSDRmdF9UaFJ0Y2VCdGd0VGFUaDROeWVDRVZmSklpUFJ5Y09acHNWUTBRM3BFcC1CWldHTmUzS25KUVc0dDd1VmdFa3VOLW5tUTdHdmUwUkM2SVJXWXhyd3BKaEhIYTBSekcwMkloYXNEakRWWkRZS0tB?oc=5) ⭐️ 7.0/10

法国竞争监管机构周二对 Meta 处以 2.75 亿欧元（约合 2.95 亿美元）罚款，理由是其滥用在该国在线广告市场的主导地位。据 France 24 报道，监管机构认定 Meta 在社交媒体在线广告领域存在滥用支配地位的行为。

rss · Reuters \(English\) · 12月15日 19:30

**背景**: Meta 为美国科技巨头，此次罚款由法国竞争监管机构作出，涉及法国本地在线广告市场。

**标签**: `#tech regulation`, `#antitrust`, `#Meta`, `#EU`, `#digital advertising`

---

<a id="item-25"></a>
## [沙特表示，OPEC+将在安全问题解决后设定产量配额 - 路透社](https://news.google.com/rss/articles/CBMivwFBVV95cUxOckFNWVJHZ0toZFNDbE54NjZVNy0wYkwtemFYZFdMNjNkQVZNdUlqOElZX0kwaHJCOExpNmQ4S0d1QXJtYUg3M2lrYTJLVG50T2RWOHJRN2wwb3FqTldaSEdMY1FDR2Y0eGFocWUwM0hiZEZhb3RiMjUtb1QtMW9aMnV1eFphRFZVek1Gb3Z0THJOV2l2QndsSGFKNENBUkZuZ2g3Zi02VWY3QmhOdjRMWDItWW5ERHV6X251TzE0SQ?oc=5) ⭐️ 7.0/10

沙特能源大臣阿卜杜勒阿齐兹·本·萨勒曼亲王周二表示，在扰乱原油出口的安全问题得到解决之前，OPEC+不会设定新的原油产量配额。相关报道称，油轮运输安全问题持续存在，沙特方面认为目前难以设定配额。路透社报道时间为 12 月 15 日 05:40（美国东部时间）。

rss · Reuters \(English\) · 12月15日 18:40

**背景**: 相关报道提到，俄罗斯和沙特在 11 月大幅削减了石油产量。此次表态将 OPEC+的产量政策与地缘政治稳定联系起来，新配额的决定被推迟。

**标签**: `#OPEC+`, `#Saudi Arabia`, `#oil markets`, `#energy policy`, `#geopolitics`

---


---

**本期模型运行状态：正常** ｜ 主通道 `nvidia/nemotron-3-ultra-550b-a55b:free` 承担 99%，自动切换 149 次（其中限流 148 次）。

模型用量：`openai:nvidia/nemotron-3-ultra-550b-a55b:free` 1644k，`openai:deepseek-flash` 13k（合计 1657k tokens）。