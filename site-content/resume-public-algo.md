---
title: "Cheng Yongru"
resumeSubtitle: "机器学习 / 深度学习算法工程师｜千万级端侧判别建模与 AI 系统工程"
type: "resume"
layout: "single"
url: "/resume/public/algo/"
resumeLanguage: "zh-CN"
alternateResumeLabel: "Agent 版"
alternateResumeURL: "/resume/public/"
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
      <h3>某终端安全厂商｜机器学习工程师</h3>
      <div class="resume-entry-meta"><time datetime="2025-05">2025 年 5 月 — 至今</time><span class="resume-badge">SECURITY</span></div>
    </header>
    <p class="resume-entry-scope">端到端负责千万级端侧恶意软件检测模型、多示例/跨模态安全算法、百万级弱监督数据治理与逆向 Agent 平台的研发上线。</p>
    <ul class="resume-highlights">
      <li><strong>高基数二进制序列建模与千万级端侧交付</strong>：主导 PE/ELF 检测模型由树模型（80+ MB）升级至 <strong>Transformer Encoder</strong>；针对近亿级唯一 32-bit 特征哈希词表爆炸，设计 <strong>16-bit 高低位拆分（65K 词表）+ <code>stride=2 Conv1d</code> 局部语义合并</strong>架构（8.8M 参数），结合 <strong>CBLoss</strong> 与特征空间对抗训练；经 ONNX INT8 量化压缩 <strong>72%+</strong>（单模型 &lt;10 MB，双模型 &lt;20 MB）随终端客户端正式发布，千万级样本基准中<strong>误报率相对降低 94%+（压降至 &lt;1%，50 万+系统白名单误报率 &lt;0.25%），召回率提升 13pp+ 至 92%+（高频仿冒远控家族查杀率 +54%+）</strong>。</li>
      <li><strong>多模态/长脚本多示例学习（MIL）与抗噪优化</strong>：针对解包多子流“包级有标签、恶意子流未知”及空白行为引发的标签错位，构建融合静态结构、字符串与 <strong>BPE 动态 API 序列</strong>的 <strong>Attention 多模态 MIL</strong>（支持 Top-K 可疑子流白盒归因），引入 <strong>GCE（广义交叉熵）退火损失</strong>抑制噪声梯度，在 70 万+去重样本集上 <strong>F1 较线上基线提升 4.08pp（达 0.957+）</strong>；针对超长恶意脚本大 Bag 显存溢出，设计数学等价全量训练的<strong>无梯度全块探路 + 最大 Logit 单块带梯度重算</strong>，配合端侧 <strong>Early-Exit</strong>（~12.5 ms/块）规避全扫开销。</li>
      <li><strong>500 万样本弱监督治理、抗漂移评估与相似检索</strong>：审计 500 万样本多引擎日志，从零实现 EM <strong>Dawid-Skene 类别混淆矩阵估计器</strong>与冲突弃权规则（剥离 90 万+伪白冲突标签）及双层 NMF 家族聚类；基于查壳剥离安装包外壳污染，废除随机切分泄露并确立<strong>时间跨期切分基准</strong>治理概念漂移；将 TLSH 局部敏感哈希按位拆解为 <strong>280 维二值向量</strong>构建 HNSW 两阶段检索（Top-1000 粗排 <strong>0.90 ms</strong> + 精排 <strong>7.31 ms</strong>），剔除 <strong>64%+</strong> 机械变种冗余。</li>
      <li><strong>小样本“零误报”伪装木马跨模态身份矛盾检测</strong>：针对高频仿冒国民软件木马在小样本下黑盒分类严重过拟合（泛化召回仅 19%）与端侧 <strong>0 误报</strong>刚性约束，将问题重构为“声称身份 vs. 真实签名”跨模态矛盾检索；自动化构建 <strong>170+ GiB / 950+ 正版软件多版本向量库</strong>，设计图标成对视觉 XGBoost（~55 KB，1.3 ms）、全节区字符串 TF-IDF 代码指纹（~50 KB，&lt;1 ms）等多算子检索与 Lua 判定框架，跨版本正版验证实现 <strong>0 误报、仿冒召回率 94.9%</strong>。</li>
      <li><strong>C/Python 内存流扩展与 32x 高性能训练基建</strong>：开发子进程隔离的 C/Python 内存流解包扩展消除磁盘 I/O（千文件中位耗时 <strong>0.399s → 0.084s，提速 4.75x</strong>），定位并向上游修复开源 C++ <code>LIEF</code> 库 PE 动态重定位解析死循环缺陷（<a href="https://github.com/lief-project/LIEF/pull/1274" target="_blank" rel="noopener noreferrer">PR #1274</a>）；结合向量化特征合并与 <strong>Apache Arrow <code>mmap</code> 零拷贝管线</strong>，将百万级样本单 Epoch 训练耗时由 <strong>16 小时压至 30 分钟（提速 32x）</strong>。</li>
      <li><strong>生产级恶意样本逆向 Agent 与动态沙箱集群 MCP</strong>：从零自研逆向 Agent 运行时，自建 <strong>5 节点 KVM 薄盘快照动态沙箱集群 MCP</strong>（回滚 ~12s）并重构静态反编译 MCP（根治管道死锁与 JVM 生命周期缺陷）；通过前缀缓存稳定化与 Checkpoint 压缩在 <strong>40M–50M Token</strong> 长程分析中达 <strong>97%+ KV Cache 命中率</strong>，自主运行 <strong>2–5 小时</strong>产出定性报告（人工约 2 天），供安全团队日常生产使用。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>国内头部通信与终端科技企业｜软件工程师</h3>
      <div class="resume-entry-meta"><time datetime="2024-04">2024 年 4 月 — 2025 年 4 月</time><span class="resume-badge">SYSTEMS</span></div>
    </header>
    <p class="resume-entry-scope">负责大型终端操作系统底层 C++ SDK 的即时通信模块（消息收发与严格有序性保证），参与跨进程通信（IPC）优化，并在缺乏常规检测工具的受限系统环境下通过埋点与源码审计定位修复 C++ 内存及 FD 泄漏缺陷。</p>
  </article>

  <article class="resume-entry resume-entry-compact">
    <header class="resume-entry-header">
      <h3>某工业新能源科技企业｜算法工程师</h3>
      <div class="resume-entry-meta"><time datetime="2023-05">2023 年 5 月 — 2024 年 4 月</time><span class="resume-badge">ALGORITHMS</span></div>
    </header>
    <p class="resume-entry-scope">承接风电运维 TB 级风机 SCADA 数据清洗与特征构造，基于 PyTorch 完成风速/功率预测及叶片缺陷视觉检测模型训练上线。</p>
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
        <time datetime="2026-02">2026 年 2 月 — 至今</time>
        <span class="resume-badge">MAINTAINER</span>
      </div>
    </header>
    <ul class="resume-highlights">
      <li><strong>核心维护与架构演进</strong>：作为轻量 Agent Runtime <strong>nanobot（50K+ GitHub Stars）核心维护者</strong>拥有独立 PR 合入权，累计贡献 <strong>1,700+ Commits</strong>、合入 <strong>1,000+ PR</strong>、审阅 <strong>370+ 社区 PR</strong>，维护 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a> 与社区开发者生态。</li>
      <li><strong>推理上下文与运行时可靠性</strong>：主导<a href="https://github.com/HKUDS/nanobot/pull/5172" target="_blank" rel="noopener noreferrer">前缀缓存友好的分层上下文压缩</a>（热缓存命中率 99.28%，兼容原生加密压缩态摘要续接）、<a href="https://github.com/HKUDS/nanobot/pull/2717" target="_blank" rel="noopener noreferrer">Dream 双阶段异步记忆</a>、<a href="https://github.com/HKUDS/nanobot/pull/5566" target="_blank" rel="noopener noreferrer">Subagent 并发准入队列</a>、<a href="https://github.com/HKUDS/nanobot/pull/3756" target="_blank" rel="noopener noreferrer">跨 Provider 熔断路由</a>与<a href="https://github.com/HKUDS/nanobot/pull/5481" target="_blank" rel="noopener noreferrer">调用观测体系</a>。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>深度学习与建模</h3><p>PyTorch、Transformer Encoder、Attention 多示例学习（MIL）、GCE 抗噪损失、对抗训练、跨模态检索</p></article>
    <article><h3>数据与相似检索</h3><p>Dawid-Skene（EM 混淆矩阵）弱监督融合、双层 NMF 聚类、跨期漂移评估、TLSH 位拆解 HNSW 检索、CBLoss</p></article>
    <article><h3>高性能与端侧</h3><p>Apache Arrow <code>mmap</code> 零拷贝管线、C/Python 内存流扩展、ONNX INT8 量化与 Early-Exit 推理、C++ IPC/内存排障</p></article>
    <article><h3>Agent 与语言</h3><p>Python（asyncio）、C/C++；超长程 Agent Runtime、Prefix Caching、KVM 动态沙箱与反编译 MCP、Langfuse</p></article>
  </div>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>北京某 211 高校｜全日制本科</h3>
    <time datetime="2019-09">2019 年 9 月 — 2023 年 6 月</time>
  </article>
</section>
