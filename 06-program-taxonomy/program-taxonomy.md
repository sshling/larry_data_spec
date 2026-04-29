# 06_Program Taxonomy 专业分类标准化

## 文件意图 / Purpose

本规范定义了 **中国职业学院专业名称的标准化体系**。
- 用途：统一职业学院专业的英文翻译，解决同一专业多个中文名称的问题
- 覆盖：19个教育部专业大类，约187个高频专业（覆盖1,554所院校95%以上的专业设置）
- 影响字段：A9（院校类别）、C2（专业目录）、C4（重点专业）、C8（留学生可选专业）、C9（英语授课专业）

---

## 核心概念 / Core Concepts

### 为什么需要标准化？

| 问题 | 解决方案 |
|------|----------|
| 同一专业多个中文名（如"机电一体化"vs"机电技术"） | 建立Aliases对照表 |
| LLM返回的中文专业名无法直接匹配 | Fuzzy match模糊匹配 |
| 同一专业在C2/C4/C8/C9中翻译不一致 | 统一使用标准化英文名 |

### 标准化流程 / Normalization Pipeline

| 步骤 | 说明 |
|------|------|
| **1. Fuzzy-match** | LLM返回中文专业名后，对照Column D（中文名）+ Column F（别名）进行匹配 |
| **2. 精确匹配** | 找到匹配 → 替换为Column E（标准化英文名） |
| **3. 无匹配** | 标记进行人工映射，然后添加到本taxonomy |
| **4. 一致性检查** | 匹配后，在C4、C8、C9、C11中使用相同的标准化名称 |

### 匹配优先级

| 优先级 | 方法 |
|--------|------|
| 1 | 精确匹配（Exact match） |
| 2 | 子字符串匹配（Substring match） |
| 3 | Levenshtein距离 ≤ 2（编辑距离模糊匹配） |
| 4 | 人工处理队列（Manual queue） |

---

## 专业分类表 / MOE Category & Programs

### 1. 农林牧渔 / Agriculture, Forestry & Animal Husbandry

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 现代农业技术 | Modern Agricultural Technology | 农业技术、农业技术与管理 |
| 园林技术 | Landscape & Horticulture Technology | 园林工程技术、园艺技术 |
| 畜牧兽医 | Animal Husbandry & Veterinary Science | 动物医学、兽医、畜牧 |
| 水产养殖技术 | Aquaculture Technology | 水产养殖、渔业 |
| 食品检验检测技术 | Food Inspection & Testing Technology | 食品检测、食品质量检测 |
| 农产品加工与质量检测 | Agricultural Product Processing & Quality Control | 农产品加工 |
| 宠物养护与驯导 | Pet Care & Training | 宠物医学、宠物临床 |
| 林业技术 | Forestry Technology | 林学、森林资源 |
| 种子生产与经营 | Seed Production & Management | 种子科学 |
| 茶叶生产与加工技术 | Tea Production & Processing | 茶艺、茶学 |

### 2. 资源环境与安全 / Resources, Environment & Safety

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 环境工程技术 | Environmental Engineering Technology | 环境监测技术、环境保护 |
| 安全技术与管理 | Safety Technology & Management | 安全工程技术、安全管理 |
| 测绘地理信息技术 | Surveying & Geomatics Technology | 工程测量技术、测绘 |
| 环境监测技术 | Environmental Monitoring Technology | 环境检测 |
| 污染修复与生态工程技术 | Pollution Remediation & Ecological Engineering | 生态环境修复 |
| 地质调查与矿产普查 | Geological Survey & Mineral Exploration | 地质调查 |
| 矿山智能开采技术 | Intelligent Mining Technology | 采矿工程、煤矿开采 |
| 气象服务 | Meteorological Services | 应用气象 |

### 3. 能源动力与材料 / Energy, Power & Materials

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 发电厂及电力系统 | Power Plant & Grid Systems | 电力系统自动化、电厂 |
| 光伏工程技术 | Solar Photovoltaic Engineering | 光伏发电、太阳能技术 |
| 风力发电工程技术 | Wind Power Engineering | 风电技术 |
| 储能材料技术 | Energy Storage Materials Technology | 新能源材料 |
| 材料工程技术 | Materials Engineering Technology | 高分子材料、材料成型 |
| 供用电技术 | Power Supply & Utilization Technology | 供电技术 |
| 热能动力工程技术 | Thermal Energy & Power Engineering | 热能工程 |
| 建筑材料工程技术 | Construction Materials Engineering | 建材、新型建筑材料 |
| 有色金属智能冶金技术 | Non-Ferrous Metal Intelligent Smelting | 冶金技术 |

### 4. 土木建筑 / Civil Engineering & Construction

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 建筑工程技术 | Construction Engineering Technology | 建筑技术、建工 |
| 建筑设计 | Architectural Design | 建筑装饰设计 |
| 工程造价 | Construction Cost Engineering | 建筑工程造价、造价 |
| 建设工程管理 | Construction Project Management | 工程管理、建筑管理 |
| 市政工程技术 | Municipal Engineering Technology | 城市建设 |
| 建筑装饰工程技术 | Architectural Decoration Engineering | 装饰装修、室内装饰 |
| 建筑智能化工程技术 | Building Intelligence Engineering | 智能建筑、楼宇自动化 |
| 建筑消防技术 | Building Fire Protection Technology | 消防工程 |
| 房地产经营与管理 | Real Estate Operations & Management | 房地产、物业管理 |
| 土木工程检测技术 | Civil Engineering Inspection Technology | 工程检测 |

### 5. 水利 / Water Conservancy & Hydropower

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 水利工程 | Water Conservancy Engineering | 水利水电工程 |
| 水利水电建筑工程 | Hydraulic & Hydroelectric Construction | 水电站建设 |
| 水利水电工程智能管理 | Smart Water Resources Management | 水利管理 |
| 水环境智能监测与治理 | Water Environment Monitoring & Governance | 水环境治理 |
| 水土保持技术 | Soil & Water Conservation Technology | 水土保持 |

### 6. 装备制造 / Equipment Manufacturing & Engineering

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 机电一体化技术 | Mechatronics Technology | 机电技术、机电工程 |
| 机械制造及自动化 | Mechanical Manufacturing & Automation | 机械制造、机械工程 |
| 数控技术 | CNC (Computer Numerical Control) Technology | 数控加工、数控编程 |
| 模具设计与制造 | Mold Design & Manufacturing | 模具技术 |
| 工业机器人技术 | Industrial Robotics Technology | 机器人技术、智能机器人 |
| 电气自动化技术 | Electrical Automation Technology | 电气工程、电气技术 |
| 智能制造装备技术 | Intelligent Manufacturing Technology | 智能制造、先进制造 |
| 新能源汽车技术 | New Energy Vehicle Technology | 新能源汽车、电动汽车技术 |
| 汽车制造与试验技术 | Automotive Manufacturing & Testing | 汽车制造、汽车工程 |
| 汽车检测与维修技术 | Automotive Inspection & Maintenance | 汽车维修、汽车检测 |
| 智能网联汽车技术 | Intelligent Connected Vehicle (ICV) Technology | 车联网、智能汽车 |
| 焊接技术与自动化 | Welding Technology & Automation | 焊接、焊工 |
| 制冷与空调技术 | Refrigeration & HVAC Technology | 制冷空调、暖通 |
| 增材制造技术 | Additive Manufacturing (3D Printing) Technology | 3D打印 |
| 机械设计与制造 | Mechanical Design & Manufacturing | 机械设计 |
| 新能源装备技术 | New Energy Equipment Technology | 新能源设备 |
| 工业设计 | Industrial Design | 产品设计 |

### 7. 生物与化工 / Biology & Chemical Engineering

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 应用化工技术 | Applied Chemical Technology | 化工技术、化学工程 |
| 生物技术类 | Biotechnology | 生物技术、生物工程 |
| 药品生物技术 | Pharmaceutical Biotechnology | 生物制药、药物制剂 |
| 石油化工技术 | Petrochemical Technology | 石化、石油加工 |
| 化妆品技术 | Cosmetics Technology | 化妆品经营与管理 |
| 分析检验技术 | Analytical Testing Technology | 工业分析、化学分析 |
| 精细化工技术 | Fine Chemical Technology | 精细化工 |

### 8. 轻工纺织 / Light Industry & Textiles

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 服装设计与工艺 | Fashion Design & Garment Technology | 服装工程、制衣 |
| 现代纺织技术 | Modern Textile Technology | 纺织、纺织工程 |
| 印刷媒体技术 | Print Media Technology | 印刷技术、数字印刷 |
| 包装策划与设计 | Packaging Design & Planning | 包装工程 |
| 皮革加工技术 | Leather Processing Technology | 皮具设计 |
| 家具设计与制造 | Furniture Design & Manufacturing | 家具工程 |
| 化妆品经营与管理 | Cosmetics Business & Management | 化妆品营销 |

### 9. 食品药品与粮食 / Food, Pharmaceuticals & Grain

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 食品智能加工技术 | Intelligent Food Processing Technology | 食品加工、食品工程 |
| 食品质量与安全 | Food Quality & Safety | 食品安全、食品卫生 |
| 药品经营与管理 | Pharmaceutical Sales & Management | 药品营销、医药商务 |
| 食品营养与健康 | Food Nutrition & Health | 营养学、食品营养 |
| 药品生产技术 | Pharmaceutical Manufacturing Technology | 药物制剂、制药 |
| 中药制药 | Traditional Chinese Medicine Manufacturing | 中药制剂 |
| 粮食工程技术与管理 | Grain Engineering & Management | 粮食工程 |

### 10. 交通运输 / Transportation & Logistics

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 空中乘务 | Aviation Service & Cabin Crew | 航空服务、空乘 |
| 民航安全技术管理 | Civil Aviation Security Management | 航空安检、民航安检 |
| 飞机机电设备维修 | Aircraft Electromechanical Maintenance | 飞机维修、航空机电 |
| 城市轨道交通运营管理 | Urban Rail Transit Operations Management | 轨道交通、地铁运营 |
| 航海技术 | Maritime Navigation Technology | 航海、船舶驾驶 |
| 道路与桥梁工程技术 | Road & Bridge Engineering Technology | 道桥工程、公路工程 |
| 汽车技术服务与营销 | Automotive Services & Marketing | 汽车营销、汽车商务 |
| 智能交通技术 | Intelligent Transportation Systems (ITS) | 交通智能化 |
| 城市轨道交通机电技术 | Urban Rail Electromechanical Technology | 轨道机电 |
| 民航运输服务 | Civil Aviation Transport Services | 民航运输、航空运输 |
| 轮机工程技术 | Marine Engineering Technology | 船舶轮机 |
| 通用航空器维修 | General Aviation Maintenance | 通航维修 |

### 11. 电子与信息 / Electronics & Information Technology

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 计算机应用技术 | Applied Computing | 计算机应用、计算机技术 |
| 软件技术 | Software Engineering Technology | 软件开发、软件工程 |
| 大数据技术 | Big Data Technology | 大数据应用、数据科学 |
| 云计算技术应用 | Cloud Computing Technology | 云计算、云平台 |
| 人工智能技术应用 | Applied Artificial Intelligence | 人工智能、AI技术 |
| 物联网应用技术 | Internet of Things (IoT) Technology | 物联网、智能物联 |
| 信息安全技术应用 | Cybersecurity Technology | 信息安全、网络安全 |
| 移动互联应用技术 | Mobile Application Development | 移动开发、APP开发 |
| 电子信息工程技术 | Electronic Information Engineering | 电子工程、电子技术 |
| 通信技术 | Telecommunications Technology | 通信工程、移动通信 |
| 数字媒体技术 | Digital Media Technology | 多媒体技术、数字传媒 |
| 区块链技术应用 | Blockchain Technology Application | 区块链 |
| 虚拟现实技术应用 | Virtual Reality (VR/XR) Technology | 虚拟现实、VR |
| 5G移动通信技术 | 5G Mobile Communications Technology | 5G通信 |
| 工业互联网技术 | Industrial Internet Technology | 工业互联网、工业4.0 |
| 密码技术应用 | Cryptography & Information Security | 密码学 |
| 计算机网络技术 | Computer Networking Technology | 网络技术、网络工程 |
| 嵌入式技术应用 | Embedded Systems Technology | 嵌入式开发 |

### 12. 医药卫生 / Medical & Health Sciences

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 护理 | Nursing | 护理学、高级护理 |
| 助产 | Midwifery | 助产学 |
| 临床医学 | Clinical Medicine | 临床 |
| 口腔医学 | Dentistry / Oral Medicine | 口腔 |
| 药学 | Pharmacy | 药学技术 |
| 中药学 | Traditional Chinese Medicine Pharmacy | 中药 |
| 医学检验技术 | Medical Laboratory Technology | 检验技术、医学检验 |
| 康复治疗技术 | Rehabilitation Therapy | 康复治疗、康复医学 |
| 医学影像技术 | Medical Imaging Technology | 影像技术、放射技术 |
| 中医学 | Traditional Chinese Medicine (TCM) | 中医 |
| 医学美容技术 | Medical Aesthetics Technology | 医美、美容医学 |
| 眼视光技术 | Optometry Technology | 验光、视光 |
| 健康管理 | Health Management | 健康服务与管理 |
| 针灸推拿 | Acupuncture & Massage Therapy | 中医针灸、推拿 |
| 预防医学 | Preventive Medicine | 公共卫生 |

### 13. 财经商贸 / Business, Finance & Commerce

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 大数据与会计 | Data-Driven Accounting | 会计、会计电算化、会计信息管理 |
| 金融服务与管理 | Financial Services & Management | 金融管理、金融学 |
| 电子商务 | E-Commerce | 电商、网络商务 |
| 市场营销 | Marketing | 营销、市场开发 |
| 工商企业管理 | Business Administration | 工商管理、企业管理 |
| 现代物流管理 | Modern Logistics Management | 物流管理、物流工程 |
| 国际经济与贸易 | International Economics & Trade | 国际贸易、国贸 |
| 连锁经营与管理 | Chain Store Operations Management | 连锁经营 |
| 跨境电子商务 | Cross-Border E-Commerce | 跨境电商 |
| 商务数据分析与应用 | Business Data Analytics | 数据分析、商务分析 |
| 关务与外贸服务 | Customs & Foreign Trade Services | 报关、外贸 |
| 网络营销与直播电商 | Digital Marketing & Livestream E-Commerce | 直播电商、新媒体营销 |
| 财富管理 | Wealth Management | 理财 |
| 保险实务 | Insurance Practice | 保险、保险经纪 |

### 14. 旅游 / Tourism & Hospitality

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 旅游管理 | Tourism Management | 旅游服务与管理 |
| 酒店管理与数字化运营 | Hospitality Management & Digital Operations | 酒店管理、饭店管理 |
| 烹饪工艺与营养 | Culinary Arts & Nutrition | 烹饪、中西餐、餐饮 |
| 导游 | Tour Guide Studies | 导游服务 |
| 会展策划与管理 | Event Planning & Management | 会展管理、展览策划 |
| 研学旅行管理与服务 | Educational Travel Management | 研学旅行 |
| 休闲服务与管理 | Leisure Services & Management | 休闲体育、休闲农业 |

### 15. 文化艺术 / Culture & Arts

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 数字媒体艺术设计 | Digital Media Art & Design | 数字艺术、新媒体艺术 |
| 艺术设计 | Art & Design | 美术设计、视觉设计 |
| 环境艺术设计 | Environmental Art & Design | 室内设计、景观设计 |
| 服装与服饰设计 | Fashion & Apparel Design | 服装设计 |
| 广告艺术设计 | Advertising Art & Design | 广告设计、平面设计 |
| 动漫设计 | Animation & Comic Design | 动画设计、动漫制作 |
| 音乐表演 | Music Performance | 声乐、器乐 |
| 舞蹈表演 | Dance Performance | 舞蹈 |
| 游戏艺术设计 | Game Art Design | 游戏设计 |
| 摄影摄像技术 | Photography & Videography | 影视摄影 |
| 首饰设计与工艺 | Jewelry Design & Craftsmanship | 珠宝设计 |
| 工艺美术品设计 | Decorative Arts & Crafts Design | 工艺美术 |

### 16. 新闻传播 / Journalism & Communication

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 新闻采编与制作 | News Editing & Production | 新闻学、新闻采编 |
| 网络新闻与传播 | Digital Journalism & Communication | 网络传播 |
| 播音与主持 | Broadcasting & Presenting | 播音主持 |
| 影视多媒体技术 | Film & Multimedia Technology | 影视技术 |
| 传播与策划 | Communication & Planning | 媒体策划 |
| 出版商务 | Publishing & Media Business | 出版发行 |

### 17. 教育与体育 / Education & Physical Education

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 学前教育 | Early Childhood Education | 幼儿教育、幼教 |
| 小学教育 | Primary Education | 小学教育学 |
| 体育教育 | Physical Education | 体育 |
| 社会体育 | Community Sports Management | 社会体育指导 |
| 运动训练 | Athletic Training | 竞技体育 |
| 体育保健与康复 | Sports Health & Rehabilitation | 运动康复 |
| 智慧健康养老服务与管理 | Smart Elderly Care Services & Management | 养老服务、老年护理 |
| 早期教育 | Early Education | 早教 |
| 心理咨询 | Psychological Counseling | 心理健康教育 |

### 18. 公安与司法 / Public Security & Justice

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 法律事务 | Legal Affairs / Paralegal Studies | 法律、法学 |
| 司法警务 | Judicial Police Services | 司法 |
| 刑事执行 | Criminal Corrections & Enforcement | 刑事司法 |
| 社区矫正 | Community Corrections | 社区矫治 |
| 安全防范技术 | Security & Surveillance Technology | 安防技术 |
| 消防救援技术 | Fire & Rescue Technology | 消防 |

### 19. 公共管理与服务 / Public Administration & Services

| 中文名 | 标准化英文名 | 别名 |
|--------|-------------|------|
| 社区管理与服务 | Community Management & Services | 社区服务 |
| 人力资源管理 | Human Resource Management | HR管理、人力资源 |
| 老年保健与管理 | Elderly Care & Health Management | 养老服务、老年服务 |
| 家政服务与管理 | Domestic Services Management | 家政学 |
| 现代殡葬技术与管理 | Modern Funeral Services Management | 殡葬管理 |
| 社会工作 | Social Work | 社工 |
| 民政服务与管理 | Civil Affairs Services & Management | 民政管理 |
| 行政管理 | Public Administration | 行政 |

---

## 使用建议 / Usage Recommendations

### 数据库存储建议

| 字段 | 说明 |
|------|------|
| program_zh | 中文专业名 |
| program_en | 标准化英文名 |
| aliases | 别名列表 |
| moe_category_num | 教育部类别编号(1-19) |
| moe_category_en | 教育部类别英文名 |

### 搜索和过滤功能

| 功能 | 实现方式 |
|------|----------|
| 英文搜索 | 直接从program_en搜索 |
| 中文别名搜索 | 从aliases搜索 |
| 类别过滤 | "显示所有医药卫生类院校" |
| 跨院校比较 | "比较5所院校的护理专业" |

---

## 难词/难句补充解释 / Glossary

| 术语 | 英文原文 | 中文解释 |
|------|----------|----------|
| **MOE Category** | Ministry of Education Category | 教育部专业大类 |
| **Taxonomy** | Taxonomy | 分类体系 |
| **Alias** | Alias | 别名，同一事物的不同名称 |
| **Fuzzy Match** | Fuzzy Match | 模糊匹配，不完全一致的匹配 |
| **Levenshtein Distance** | Levenshtein Distance | 编辑距离，两个字符串之间差异的度量 |
| **Substring Match** | Substring Match | 子字符串匹配 |
| **Normalization** | Normalization | 标准化，将不同格式统一为标准格式 |
| **CNC** | Computer Numerical Control | 计算机数字控制，数控技术 |
| **HVAC** | Heating, Ventilation and Air Conditioning | 供暖、通风与空调 |
| **ICV** | Intelligent Connected Vehicle | 智能网联汽车 |
| **TCM** | Traditional Chinese Medicine | 中医 |
| **ITS** | Intelligent Transportation Systems | 智能交通系统 |

---

## 覆盖范围和更新 / Coverage & Growth

| 指标 | 值 |
|------|---|
| 覆盖MOE类别 | 19/19（100%） |
| 程序数量 | 187个 |
| 院校覆盖率 | ~95%的专业设置 |
| 预期更新周期 | 每3-5年（教育部专业目录更新） |
| 下次大规模更新 | ~2026-2027年 |

---

## 与其他文档的关联

| 文档 | 关系 |
|------|------|
| 03_China LLM Extraction | CN→EN Translation Prompt中引用了Top 30程序名称 |
| 02_Prompt Master | C2（专业目录）的标准化参考 |
| 01_Card View Spec | C2（专业目录）用于Rich模式的Slot 4a |
