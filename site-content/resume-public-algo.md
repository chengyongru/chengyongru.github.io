---
title: "程泳儒"
type: "resume"
layout: "single"
url: "/resume/public/algo/"
resumeLanguage: "zh-CN"
alternateResumeLabel: "Agent 版"
alternateResumeURL: "/resume/public/"
hideResumeLocation: true
robotsNoIndex: true
searchHidden: true
outputs: ["HTML"]
build:
  list: "never"
  publishResources: false
---

<section class="resume-section resume-experience" aria-labelledby="work-experience-heading">
  <header class="resume-section-heading">
    <h2 id="work-experience-heading">工作经历</h2>
  </header>

  <article class="resume-entry resume-entry-featured">
    <header class="resume-entry-header">
      <h3>安全技术企业｜机器学习工程师</h3>
      <div class="resume-entry-meta"><time datetime="2025">2025 — 至今</time><span class="resume-badge">SECURITY</span></div>
    </header>
    <p class="resume-entry-scope">负责恶意代码检测模型换代、多模态与多示例检测算法、大规模弱监督数据管线及自动逆向 Agent 的设计与交付。</p>
    <ul class="resume-highlights">
      <li><strong>端侧检测模型换代与量化</strong>：负责检测模型由传统树模型换代为 <strong>Transformer Encoder</strong>：设计数千万规模 32-bit 哈希的 16-bit 拆分（词表 65K）与 <code>stride=2 Conv1d</code> 局部特征还原，配合 <strong>CBLoss</strong>、梯度对抗训练及 ONNX INT8 量化（模型体积缩小逾 70%）交付低资源环境推理，在千万级样本基准上较旧基线大幅降低误报并提升召回。</li>
      <li><strong>多模态多示例检测与训练显存方案</strong>：设计融合静态结构、字符串与 BPE 动态 API 序列的 <strong>Attention 多示例模型</strong>，在仅有包级标签且动态行为易未触发的场景下定位高权重可疑子流辅助排误报，引入<strong>广义交叉熵损失</strong>抑制标签噪声，数十万去重样本 F1 较基线提升约 4 个百分点；针对超长脚本滑窗数千分块显存溢出，设计 <code>no_grad</code> 分批定位最大 Logit 块后单块回传梯度的训练方案，不截断分块的同时控住显存。</li>
      <li><strong>弱监督标签清理与样本去重管线</strong>：负责数百万样本弱监督数据清理与评测体系建设：从零实现 EM 版 <strong>Dawid-Skene</strong> 估计多扫描源混淆矩阵并剔除高冲突源；定位打包外壳特征同构污染与跨年概念漂移，剥离外壳并建立按时间切分的泛化评测标准；设计 70 位 Hex TLSH 按位展开 280 维二值向量的“HNSW 粗排 + 精确重排”检索管线，替代 <code>O(N)</code> 线性扫描，清掉样本库逾六成机械变种冗余。</li>
      <li><strong>仿冒安装包识别方案</strong>：负责伪装安装包检测，针对小样本黑盒分类严重过拟合外壳且要求极低误报的约束，推翻端到端分类路线，构建大规模多版本白样本库并设计图标视觉特征、内置代码字符串与数字签名一致性判定方案，跨版本留出验证实现零误报与高检出。</li>
      <li><strong>特征提取与训练数据管线</strong>：重设计大规模样本训练数据管线：编写 C/Python 内存流解包接口替代临时文件读写使中位耗时缩短约 4.7x，结合 <strong>Apache Arrow <code>mmap</code> 多进程零拷贝</strong>，将百万样本单 Epoch 训练从十余小时压至半小时级；并用 <code>py-spy</code> 定位第三方 C++ 二进制解析扩展持 GIL 死循环根因（特定结构解析未推进流指针）并修复。</li>
      <li><strong>自动逆向 Agent 与动态沙箱</strong>：从零设计并落地二进制逆向专用 Agent 与多节点 KVM 薄盘快照沙箱集群 MCP（秒级回滚），并完成静态反编译 MCP 并发改造（解决管道死锁与单连接误停全局后端）；单任务支持数千万 Token、运行数小时自动产出初筛报告，以进程 ACL 保护宿主服务。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>大型互联网与科技企业｜软件工程师</h3>
      <div class="resume-entry-meta"><time datetime="2024">2024 — 2025</time><span class="resume-badge">SYSTEMS</span></div>
    </header>
    <p class="resume-entry-scope">负责客户端基础通信 C++ SDK 开发，承担即时消息收发有序性、跨进程通信实现，以及通过日志埋点与代码审计排查修复 C++ 内存和文件描述符泄漏。</p>
  </article>

  <article class="resume-entry resume-entry-compact">
    <header class="resume-entry-header">
      <h3>数据智能企业｜算法工程师</h3>
      <div class="resume-entry-meta"><time datetime="2023">2023 — 2024</time><span class="resume-badge">ALGORITHMS</span></div>
    </header>
    <p class="resume-entry-scope">处理 TB 级设备传感器时序数据，基于 PyTorch 做多变量时序预测和巡检图像缺陷检测模型的训练部署。</p>
  </article>
</section>

<section class="resume-section resume-open-source" aria-labelledby="open-source-heading">
  <header class="resume-section-heading">
    <h2 id="open-source-heading">开源项目</h2>
  </header>
  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3><a href="https://github.com/HKUDS/nanobot" target="_blank" rel="noopener noreferrer">nanobot</a>｜核心维护者</h3>
      <div class="resume-entry-meta">
        <time datetime="2026">2026 — 至今</time>
        <span class="resume-badge">MAINTAINER</span>
      </div>
    </header>
    <ul class="resume-highlights">
      <li><strong>Agent Harness 与 Token 效率</strong>：作为开源轻量 Agent Runtime <strong>nanobot（50K+ GitHub Stars）</strong>核心维护者，负责核心演进与社区 PR 审阅（合入 950+、审阅 370+）；设计 <a href="https://github.com/HKUDS/nanobot/pull/6824" target="_blank" rel="noopener noreferrer">MCP 按需工具发现</a>降常驻 Schema 开销，设计复用 Prefix Cache 的<a href="https://github.com/HKUDS/nanobot/pull/5172" target="_blank" rel="noopener noreferrer">分层压缩</a>与无向量库 <a href="https://github.com/HKUDS/nanobot/pull/2717" target="_blank" rel="noopener noreferrer">Dream 记忆</a>/<a href="https://github.com/HKUDS/nanobot/pull/3048" target="_blank" rel="noopener noreferrer">Skills 沉淀</a>，统一 <a href="https://github.com/HKUDS/nanobot/pull/6336" target="_blank" rel="noopener noreferrer">SQLite 存储</a>与<a href="https://github.com/HKUDS/nanobot/pull/7014" target="_blank" rel="noopener noreferrer">覆盖索引</a>（千条会话冷查 3,123 ms → 42 ms）。</li>
      <li><strong>多会话 WebUI 与并发控制</strong>：负责<a href="https://github.com/HKUDS/nanobot/pull/6761" target="_blank" rel="noopener noreferrer">多会话 WebUI</a> 交互设计与前端架构，降低多任务并行切窗与进度跟踪开销，落地流式断连恢复与<a href="https://github.com/HKUDS/nanobot/pull/6851" target="_blank" rel="noopener noreferrer">乐观更新</a>；设计单会话执行/停机模型 <a href="https://github.com/HKUDS/nanobot/pull/6699" target="_blank" rel="noopener noreferrer">SessionInbox</a> 并用 TLA+ 验证并发竞态，建立 <a href="https://github.com/HKUDS/nanobot/pull/5566" target="_blank" rel="noopener noreferrer">Subagent 信号量并发队列</a>与<a href="https://github.com/HKUDS/nanobot/pull/6166" target="_blank" rel="noopener noreferrer">静态导入边界检查</a>。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>模型与算法</h3><p>PyTorch、Transformer、Attention 多示例学习、广义交叉熵抗噪损失、对抗训练、CBLoss</p></article>
    <article><h3>数据与检索</h3><p>EM / Dawid-Skene 弱监督去噪、按时间切分概念漂移评估、TLSH 位展开与 HNSW 相似检索</p></article>
    <article><h3>训练与推理</h3><p>Apache Arrow <code>mmap</code> 零拷贝管线、C/Python 内存流扩展、ONNX INT8 量化、C++ 跨进程通信与内存排查</p></article>
    <article><h3>Agent 与语言</h3><p>Python/asyncio、C/C++、TypeScript；Agent Runtime、SQLite、KVM 沙箱与反编译 MCP</p></article>
  </div>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
