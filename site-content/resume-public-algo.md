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
    <p class="resume-entry-scope">主导检测引擎从数据、架构选型、训练 Infra 到低资源部署的全链路换代，及多模态检测与自动逆向 Agent。</p>
    <ul class="resume-highlights">
      <li><strong>二进制检测架构设计与极致部署</strong>：针对严格包体与纯 CPU 扫描延迟约束，用轻量 Transformer Encoder 替代硬编码传统树模型。直面数千万 32-bit 哈希致朴素嵌入表体积爆炸无法本地部署的问题，设计 16-bit 拆分（65K 词表）与 <code>stride=2 Conv1d</code> 融合还原单哈希表征并压缩序列长度，配合 CBLoss（长尾失衡）、梯度对抗训练（变种鲁棒）与 INT8/ONNX Runtime 协同优化（单模型 <strong>10 MB 级、体积缩逾 70%</strong>，精度近乎无损），突破体积与 CPU 扫描耗时瓶颈，千万级样本基准上<strong>误报率下降超一个数量级、召回率提升十余个百分点</strong>。</li>
      <li><strong>多模态多示例检测与长脚本 <code>Max-MIL</code> 训练</strong>：设计融合静态结构、字符串与 BPE 动态 API 序列的 Attention 多示例模型，在仅有包级标签且动态行为未触发时定位高权重可疑子流辅助排误报，引入广义交叉熵损失抑制标签噪声，在数十万去重样本上较线上基线 <strong>F1 提升约 4 个百分点</strong>。针对超长脚本滑窗数千分块显存溢出（避免截断漏检填充隐藏载荷），用 <code>Max-MIL</code> 以 <code>no_grad</code> 分批定位最大 Logit 块单块回传梯度控显存。</li>
      <li><strong>弱监督标签清理与同源去重</strong>：面向数百万弱监督样本实现 EM 版 Dawid-Skene 估计多扫描源混淆矩阵并剔除冲突源，<strong>清理近两成冲突白标签</strong>。设计 TLSH 二值表示的 HNSW 粗排 + 精确重排防同源变种跨集泄漏，<strong>清掉逾六成机械变种冗余</strong>。剥离打包外壳同构特征并建立按时间切分的泛化评测，消除同源与外壳导致的离线虚高。</li>
      <li><strong>端到端训练 Infra 搭建与加速</strong>：从零搭建覆盖亿级样本特征入库、离线数据集构建、PyTorch Lightning 训练、私有 WandB 实验追踪到 ONNX 自动导出与数值对齐校验的训练评测 Infra。特征侧以 C/Python 内存流解包替代磁盘临时文件提速<strong>数倍</strong>，向量化重构百万级样本特征标签合并（<strong>小时级 → 分钟级</strong>）。训练侧以离线 Apache Arrow <code>mmap</code> 零拷贝替代散文件 I/O，消除数据加载瓶颈，百万样本单 Epoch 由<strong>十余小时缩至半小时级</strong>。</li>
      <li><strong>自动逆向 Agent 与动态沙箱</strong>：基于 <code>nanobot</code> 实现二进制逆向 Agent，协同反检测 QEMU/KVM 多节点快照沙箱 MCP（秒级回滚）及并发改造静态反编译 MCP（解决死锁与误停后端）做静动态交叉验证。单任务处理<strong>数千万 Token（KV Cache 命中 95%+）</strong>，数小时产出报告<strong>替代天级人工初筛</strong>，以权限隔离与审计保障无人值守。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>大型科技企业｜软件工程师</h3>
      <div class="resume-entry-meta"><time datetime="2024">2024 — 2025</time><span class="resume-badge">SYSTEMS</span></div>
    </header>
    <p class="resume-entry-scope">负责客户端基础通信 C++ SDK 开发，承担即时消息收发有序性、跨进程通信实现，以及通过日志埋点与代码审计排查修复内存与文件描述符泄漏。</p>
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
      <li><strong>上下文管理、Prefix Cache 优化与长期记忆</strong>：纯自研 HKUDS 轻量 Agent Runtime（<strong>50K+ Stars</strong>，支持 18 个 IM 渠道与 30+ 模型），承担约半数核心开发与 PR 评审合入。设计不破坏 Prefix Cache 的尾追加摘要压缩、空闲预压缩与按工具调用边界的跨窗口滚动压缩，配合 MCP Tool Search 控制 Token 成本，基于同一套摘要实现无向量库长期记忆抽取。</li>
      <li><strong>长程任务、流式状态同步与形式化验证</strong>：支持子 Agent 异步并发执行与随时切回前台接管，统一封装多模型 Tool Calling 与流式协议并实现异常自动 Failover，维护 <code>bwrap</code>/<code>seatbelt</code> 命令执行沙箱。针对 WebSocket 断线重连与多会话并发切换的状态错乱，建立十余组 TLA+ 状态机模型（TLC 单组最高穷举 <strong>47 万+ 状态</strong>）并在客户端代码自动回放验证。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>模型与算法</h3><p>PyTorch、Transformer、Attention 多示例学习、广义交叉熵抗噪损失、梯度对抗训练、CBLoss</p></article>
    <article><h3>数据与检索</h3><p>EM / Dawid-Skene 弱监督去噪、按时间切分概念漂移评估、TLSH 二值表示与 HNSW 相似检索</p></article>
    <article><h3>训练与推理</h3><p>PyTorch Lightning、WandB、Arrow <code>mmap</code>/Parquet 管线、模型压缩与低资源 CPU 推理优化、C++ 内存排查</p></article>
    <article><h3>系统与 Agent</h3><p>Python/asyncio、C/C++、Linux、Agent Runtime、KV Cache、TLA+/TLC、QEMU/KVM 沙箱、反编译</p></article>
  </div>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
