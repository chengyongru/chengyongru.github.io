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
    <p class="resume-entry-scope">负责恶意代码检测模型换代、多模态与多示例检测算法、大规模弱监督数据与训练 Infra 建设及自动逆向 Agent 落地。</p>
    <ul class="resume-highlights">
      <li><strong>二进制检测模型换代与量化</strong>：负责恶意代码检测模型由传统树模型换代为 Transformer Encoder；针对数千万规模 32-bit 哈希设计 16-bit 拆分（词表 65K）与 <code>stride=2 Conv1d</code> 合并高低 16-bit 还原单哈希表征，配合 CBLoss（长尾失衡）、梯度对抗训练（变种鲁棒）与 ONNX INT8 量化，将单模型压至 <strong>10 MB 级（体积缩小逾 70%）</strong>，满足低资源 CPU 推理约束；千万级裸模型基准上<strong>误报率下降超一个数量级、召回率提升十余个百分点</strong>。</li>
      <li><strong>多模态多示例检测与长脚本 Max-MIL 训练</strong>：设计融合静态结构、字符串与 BPE 动态 API 序列的 Attention 多示例模型，在仅有包级标签且动态行为未触发时定位高权重可疑子流辅助排误报，引入广义交叉熵损失抑制标签噪声，较原在用模型基线在数十万去重样本上 <strong>F1 提升约 4 个百分点</strong>；另针对超长脚本（防恶意载荷藏于大段填充代码后被截断）滑窗数千分块显存溢出，设计长脚本 Max-MIL 训练方案，以 <code>no_grad</code> 分批定位最大 Logit 块再单块回传梯度，避免截断并控住显存。</li>
      <li><strong>弱监督标签清理与同源去重</strong>：面向数百万弱监督样本实现 EM 版 Dawid-Skene 估计多扫描源混淆矩阵并剔除高冲突源，<strong>清理近两成冲突白标签</strong>；为筛选二进制样本并防止同源变种跨训练/测试集泄漏，设计基于 TLSH 二值表示的 HNSW 近似粗排 + 精确重排，替代 <code>O(N)</code> 线性扫描并<strong>清掉逾六成机械变种冗余</strong>；定位打包外壳特征同构污染与跨年概念漂移，剥离外壳并建立按时间切分的泛化评测标准，暴露并消除同源与外壳导致的离线虚高。</li>
      <li><strong>训练 Infra 与硬件吞吐优化</strong>：围绕定位训练卡顿与提升既有硬件利用率重构数据管线：特征提取侧用 <code>py-spy</code> 定位并修复第三方 C++ 二进制解析扩展持 GIL 死循环，以 C/Python 内存流解包替代临时文件读写提速<strong>数倍</strong>；训练侧以离线 Apache Arrow <code>mmap</code> 零拷贝替代散文件 I/O，百万样本单 Epoch 由<strong>十余小时 → 半小时级</strong>。</li>
      <li><strong>自动逆向 Agent 与动态沙箱</strong>：基于 <code>nanobot</code> 底座落地二进制逆向专用 Agent，协同基于反检测 QEMU/KVM 搭建的多节点薄盘快照沙箱集群 MCP（秒级回滚）及并发改造后的静态反编译 MCP（解决管道死锁与单连接误停全局后端）做静动态交叉验证；依托前缀缓存与上下文压缩支撑单任务累计千万级 Token（<strong>KV Cache 命中 95%+</strong>），数小时产出初筛报告<strong>替代人工天级初筛</strong>，以 OS 进程权限隔离与执行前审计保障无人值守运行。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>大型科技企业｜软件工程师</h3>
      <div class="resume-entry-meta"><time datetime="2024">2024 — 2025</time><span class="resume-badge">SYSTEMS</span></div>
    </header>
    <p class="resume-entry-scope">负责客户端基础通信 C++ SDK 开发，承担即时消息收发有序性、跨进程通信实现，以及通过日志埋点与代码审计排查修复 C++ 内存与文件描述符泄漏。</p>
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
      <li><strong>Agent Runtime 与推理系统</strong>：HKUDS 开源 nanobot（<strong>50K+ GitHub Stars</strong>）核心维护者，负责核心 Harness 架构与推理降本：设计 MCP 按需工具发现、同会话尾追加摘要（保前缀复用热 Prefix Cache）、缓存过期前预压缩与跨窗口滚动压缩；将分散日志统一收口至 SQLite 会话存储并支持冷启动增量回放；将独立 Subagent 统一收归为 <code>AgentLoop</code> 后台会话并设计 <code>SessionInbox</code>（轻量 TLA+ 校验停机竞态），主导渠道准入与 SSRF 防护，参与审阅并维护 OS 沙箱边界。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>模型与算法</h3><p>PyTorch、Transformer、Attention 多示例学习、广义交叉熵抗噪损失、梯度对抗训练、CBLoss</p></article>
    <article><h3>数据与检索</h3><p>EM / Dawid-Skene 弱监督去噪、按时间切分概念漂移评估、TLSH 二值表示与 HNSW 相似检索</p></article>
    <article><h3>训练与推理</h3><p>Apache Arrow <code>mmap</code> 零拷贝、C/Python 内存流扩展、ONNX INT8 量化与低资源推理、C++ IPC 与内存排查</p></article>
    <article><h3>系统与 Agent</h3><p>Python/asyncio、C/C++、Linux、LLM Agent、MCP、KV Cache、SQLite、QEMU/KVM 沙箱、反编译</p></article>
  </div>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
