---
title: "程泳儒"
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
    <p class="resume-entry-scope">负责恶意样本判别式检测模型、多示例与跨模态检测算法、大规模弱监督数据治理及内部自动逆向 Agent 的研发与交付。</p>
    <ul class="resume-highlights">
      <li><strong>高基数二进制序列检测建模与量化部署</strong>：将检测模型由传统树模型升级为 <strong>Transformer Encoder</strong>；针对数千万规模 32-bit 离散特征哈希引发的词表爆炸，将其拆分为 16-bit 高低位子块（65K 词表）并通过 <code>stride=2 Conv1d</code> 还原局部特征语义，配合 <strong>CBLoss</strong> 与特征空间梯度对抗训练；经 ONNX INT8 量化将模型体积压缩逾 70% 后交付低资源环境推理，在千万级样本基准上较旧基线大幅降低误报并提升检出召回。</li>
      <li><strong>多模态抗噪多示例学习（MIL）与大 Bag 显存控制</strong>：针对解包多子流“仅知包级标签、未知具体恶意子流”及行为未触发导致的标签-特征错位，构建融合静态结构、字符串与 BPE 动态 API 序列的 <strong>Attention 多模态 MIL</strong>（支持定位高权重可疑子流辅助误报归因），引入 <strong>GCE（广义交叉熵）</strong>有界梯度抑制错位噪声拉扯，在数十万级去重样本集上较基线提升约 4 个百分点 F1；针对超长恶意脚本滑窗数千分块引发的大 Bag 显存溢出，设计 <code>no_grad</code> 分批探路定位最大 Logit 块后仅对该块重跑单次带梯度前向，并在推理侧配置高置信度 <strong>Early-Exit</strong> 提前终止扫描。</li>
      <li><strong>弱监督标签降噪、概念漂移治理与相似样本检索</strong>：针对数百万样本多扫描源标签冲突与同源偏置，从零实现基于 EM 的 <strong>Dawid-Skene 类别混淆矩阵估计</strong>与高冲突源弃权策略；从特征完备性检验出发剥离打包外壳同构污染样本，废除随机切分导致的时空泄露并确立<strong>按时间跨期切分基准</strong>评估概念漂移；针对传统 TLSH 距离仅能 <code>O(N)</code> 线性扫描的瓶颈，将 70 位 Hex 哈希按位展开为 280 维二值向量构建“HNSW 粗排 + 精确重排”两阶段检索，清理样本库逾六成机械变种冗余。</li>
      <li><strong>小样本零误报约束下的伪装样本身份矛盾核验</strong>：针对伪装软件在少量标注样本下直接训练端到端分类器严重过拟合外壳及极低误报要求，将问题从黑盒分类重构为“样本外显声称身份与数字签名真实身份”的跨模态矛盾核验；构建大规模多版本白样本基准库，联合视觉结构特征、内部代码库字符串分布与签名交叉判定，在跨版本留出验证集上实现零误报与高检出率。</li>
      <li><strong>C++ 解析死循环排障、内存流扩展与 Arrow 训练管线</strong>：使用 <code>py-spy</code> 定位多进程特征提取在第三方 C++ 二进制解析扩展内持 GIL 挂起的根因（特定结构解析未推进流指针导致死循环），修复解析逻辑并补充独立子进程硬超时隔离；编写 C/Python 内存流解包接口替代磁盘临时读写（中位耗时缩短约 4.7x），配合 <strong>Apache Arrow <code>mmap</code> 多进程零拷贝数据管线</strong>，将百万级样本单 Epoch 训练耗时由十余小时降至半小时级。</li>
      <li><strong>自动逆向 Agent 与动态沙箱集群</strong>：自研内部逆向分析 Agent，搭建基于三层 <code>qcow2</code> 薄盘与运行态内存快照的多节点 KVM 沙箱集群 MCP（秒级快照回滚）并修复静态反编译 MCP 管道阻塞死锁与后端运行时生命周期缺陷；通过静态前缀锁定与带锁 Checkpoint 压缩在数千万 Token 长任务中维持高比例 KV Cache 命中率，单次连续运行数小时产出可溯源初筛报告。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>大型互联网与科技企业｜软件工程师</h3>
      <div class="resume-entry-meta"><time datetime="2024">2024 — 2025</time><span class="resume-badge">SYSTEMS</span></div>
    </header>
    <p class="resume-entry-scope">负责客户端基础通信 C++ SDK 开发（即时消息收发与严格时序一致性保证），参与跨进程通信（IPC）优化，通过日志埋点与代码审计排查修复 C++ 内存及文件描述符（FD）泄漏。</p>
  </article>

  <article class="resume-entry resume-entry-compact">
    <header class="resume-entry-header">
      <h3>数据智能企业｜算法工程师</h3>
      <div class="resume-entry-meta"><time datetime="2023">2023 — 2024</time><span class="resume-badge">ALGORITHMS</span></div>
    </header>
    <p class="resume-entry-scope">处理 TB 级设备传感器时序数据，基于 PyTorch 完成多变量时序预测及巡检图像缺陷检测模型的训练部署。</p>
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
      <li><strong>核心维护</strong>：参与开源轻量 Agent Runtime <strong>nanobot（50K+ GitHub Stars）</strong>架构演进、核心机制开发与社区 PR 审阅合入（合入 950+ PR、审阅 370+ 社区 PR），维护 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a>。</li>
      <li><strong>上下文与运行时机制</strong>：设计并实现<a href="https://github.com/HKUDS/nanobot/pull/5172" target="_blank" rel="noopener noreferrer">复用 Prefix Cache 的分层上下文压缩</a>（兼容原生加密压缩态二次摘要提取与 <a href="https://github.com/HKUDS/nanobot/pull/5694" target="_blank" rel="noopener noreferrer">Summary Checkpoint 回放</a>）、<a href="https://github.com/HKUDS/nanobot/pull/2717" target="_blank" rel="noopener noreferrer">Dream 双阶段异步记忆</a>、<a href="https://github.com/HKUDS/nanobot/pull/5566" target="_blank" rel="noopener noreferrer">Subagent 容量准入队列</a>与<a href="https://github.com/HKUDS/nanobot/pull/3756" target="_blank" rel="noopener noreferrer">跨 Provider 软故障熔断路由</a>。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>深度学习与建模</h3><p>PyTorch、Transformer Encoder、Attention 多示例学习（MIL）、GCE 抗噪损失、对抗训练、跨模态特征核验</p></article>
    <article><h3>数据与相似检索</h3><p>Dawid-Skene（EM 混淆矩阵）弱监督融合、跨期概念漂移评估、TLSH 位展开 HNSW 两阶段检索、CBLoss</p></article>
    <article><h3>训练与推理工程</h3><p>Apache Arrow <code>mmap</code> 零拷贝管线、C/Python 内存流扩展、ONNX INT8 量化与 Early-Exit 推理、C++ IPC/内存排障</p></article>
    <article><h3>Agent 与语言</h3><p>Python（asyncio）、C/C++；Agent Runtime、Prefix Caching、KVM 薄盘快照沙箱与反编译 MCP</p></article>
  </div>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
