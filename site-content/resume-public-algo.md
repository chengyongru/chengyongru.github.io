---
title: "Cheng Yongru"
resumeSubtitle: "机器学习工程师｜判别式建模与 AI 系统工程"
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
    <p class="resume-entry-scope">负责恶意样本判别式检测模型、多示例与多模态检测算法、大规模弱监督数据治理及内部自动逆向 Agent 的研发与落地。</p>
    <ul class="resume-highlights">
      <li><strong>高基数二进制序列检测建模与量化部署</strong>：将检测模型由传统树模型升级为 <strong>Transformer Encoder</strong>；针对数千万规模 32-bit 离散特征哈希导致的词表膨胀问题，将其拆分为 16-bit 高低位子块并通过 <code>stride=2 Conv1d</code> 合并局部特征，配合 <strong>CBLoss</strong> 与特征空间梯度对抗训练；经 ONNX INT8 量化将模型体积压缩逾 70% 后交付低资源环境推理，在千万级样本基准上较旧基线大幅降低误报并提升检出召回。</li>
      <li><strong>多模态与长脚本多示例学习（MIL）</strong>：针对解包多子流“仅知包级标签、未知具体恶意子流”及行为未触发导致的标签错位，构建融合静态结构、字符串与 BPE 动态 API 序列的 <strong>Attention 多模态 MIL</strong>（输出高权重子流辅助误报归因），使用 <strong>GCE（广义交叉熵）</strong>降低错位噪声样本梯度拉扯，在数十万级去重样本集上较基线提升约 4 个百分点 F1；针对长脚本滑窗分块过多引发的显存溢出，先以 <code>no_grad</code> 分批遍历全部分块定位最大 Logit 块，再仅对该块执行单次带梯度前向，并在推理侧配置高置信度 <strong>Early-Exit</strong>。</li>
      <li><strong>弱监督标签整理、抗漂移评估与相似样本检索</strong>：分析数百万样本的多扫描源日志，从零实现基于 EM 的 <strong>Dawid-Skene 类别混淆矩阵估计</strong>与高冲突源弃权规则，结合层次化 NMF 做家族细化聚类；依据打包特征剥离外壳污染样本，改随机切分为<strong>按时间跨期划分</strong>以评估概念漂移下的真实泛化；将 TLSH 局部敏感哈希按位展开为二值稠密向量构建 HNSW 两阶段相似检索（毫秒级粗排 + 精确重排），过滤逾六成重复机械变种。</li>
      <li><strong>小样本伪装样本多模态一致性核验</strong>：针对伪装软件在少量标注样本下直接训练端到端分类器严重过拟合及业务极低误报要求，改为核验“样本外显身份与真实签名是否矛盾”；自动化构建大规模多版本白样本特征库，组合视觉成对特征轻量树模型、内部字符串 TF-IDF 分布与元数据算子做交叉核验，在跨版本留出验证集上保持零误报与高检出率。</li>
      <li><strong>内存流解包接口与训练管线加速</strong>：编写子进程隔离的 C/Python 内存流解包扩展替代磁盘临时文件读写（单样本中位耗时缩短约 4.7x），使用 <code>py-spy</code> 定位修复第三方 C++ 二进制解析库处理特定结构时的死循环缺陷并补充超时进程隔离；配合向量化特征合并与 <strong>Apache Arrow <code>mmap</code> 数据管线</strong>，将百万级样本单 Epoch 训练耗时由十余小时缩短至半小时级。</li>
      <li><strong>恶意样本自动逆向 Agent 与动态沙箱集群</strong>：开发内部逆向分析 Agent，搭建多节点 KVM 薄盘快照动态沙箱集群 MCP 并改造静态反编译 MCP（修复子进程管道阻塞死锁与会话断开误停后端运行时问题）；通过固定前缀缓存与 Checkpoint 压缩在数千万 Token 长任务中维持高比例 KV Cache 命中率，单任务连续运行数小时输出可溯源初筛报告。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>大型互联网与科技企业｜软件工程师</h3>
      <div class="resume-entry-meta"><time datetime="2024">2024 — 2025</time><span class="resume-badge">SYSTEMS</span></div>
    </header>
    <p class="resume-entry-scope">负责客户端基础通信 C++ SDK 开发（即时消息收发与时序一致性保证），参与跨进程通信（IPC）优化，通过日志埋点与代码审计排查修复 C++ 内存及文件描述符（FD）泄漏。</p>
  </article>

  <article class="resume-entry resume-entry-compact">
    <header class="resume-entry-header">
      <h3>数据智能企业｜算法工程师</h3>
      <div class="resume-entry-meta"><time datetime="2023">2023 — 2024</time><span class="resume-badge">ALGORITHMS</span></div>
    </header>
    <p class="resume-entry-scope">处理 TB 级设备传感器时序数据并构建多维特征，基于 PyTorch 完成多变量时序预测及巡检图像缺陷检测模型的训练部署。</p>
  </article>
</section>

<section class="resume-section resume-open-source" aria-labelledby="open-source-heading">
  <header class="resume-section-heading">
    <h2 id="open-source-heading">开源项目</h2>
  </header>
  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3><a href="https://github.com/HKUDS/nanobot" target="_blank" rel="noopener noreferrer">nanobot</a>｜核心维护者（Core Maintainer）</h3>
      <div class="resume-entry-meta">
        <time datetime="2026">2026 — 至今</time>
        <span class="resume-badge">MAINTAINER</span>
      </div>
    </header>
    <ul class="resume-highlights">
      <li><strong>项目维护</strong>：参与开源轻量 Agent Runtime <strong>nanobot（50K+ GitHub Stars）</strong>架构演进、特性开发与社区 PR 审阅合入（合入 950+ PR、审阅 370+ 社区 PR），维护文档站 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a>。</li>
      <li><strong>上下文与运行时机制</strong>：设计并实现<a href="https://github.com/HKUDS/nanobot/pull/5172" target="_blank" rel="noopener noreferrer">复用 Prefix Cache 的分层上下文压缩</a>（兼容原生加密压缩态二次摘要提取）、<a href="https://github.com/HKUDS/nanobot/pull/2717" target="_blank" rel="noopener noreferrer">Dream 双阶段异步记忆</a>、<a href="https://github.com/HKUDS/nanobot/pull/5566" target="_blank" rel="noopener noreferrer">Subagent 并发排队调度</a>、<a href="https://github.com/HKUDS/nanobot/pull/3756" target="_blank" rel="noopener noreferrer">跨 Provider 故障转移与熔断</a>及<a href="https://github.com/HKUDS/nanobot/pull/5481" target="_blank" rel="noopener noreferrer">调用观测模块</a>。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>深度学习与建模</h3><p>PyTorch、Transformer Encoder、Attention 多示例学习（MIL）、GCE 抗噪损失、对抗训练、多模态特征检索</p></article>
    <article><h3>数据与相似检索</h3><p>Dawid-Skene（EM 混淆矩阵）弱监督标签融合、NMF 聚类、跨期漂移评估、TLSH 位展开 HNSW 检索、CBLoss</p></article>
    <article><h3>训练与推理工程</h3><p>Apache Arrow <code>mmap</code> 数据管线、C/Python 内存流扩展、ONNX INT8 量化与 Early-Exit 推理、C++ IPC/内存排障</p></article>
    <article><h3>Agent 与语言</h3><p>Python（asyncio）、C/C++；Agent Runtime、Prefix Caching、KVM 动态沙箱与反编译 MCP、Langfuse</p></article>
  </div>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
