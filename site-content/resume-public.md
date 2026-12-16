---
title: "程泳儒"
type: "resume"
layout: "single"
url: "/resume/public/"
resumeLanguage: "zh-CN"
alternateResumeLabel: "算法版"
alternateResumeURL: "/resume/public/algo/"
hideResumeLocation: true
robotsNoIndex: true
searchHidden: true
outputs: ["HTML"]
build:
  list: "never"
  publishResources: false
---

<section class="resume-section resume-open-source" aria-labelledby="open-source-heading">
  <header class="resume-section-heading">
    <h2 id="open-source-heading">开源项目</h2>
  </header>
  <article class="resume-entry resume-entry-featured">
    <header class="resume-entry-header">
      <h3><a href="https://github.com/HKUDS/nanobot" target="_blank" rel="noopener noreferrer">nanobot</a>｜核心维护者</h3>
      <div class="resume-entry-meta">
        <time datetime="2026">2026 — 至今</time>
        <span class="resume-badge">MAINTAINER</span>
      </div>
    </header>
    <p class="resume-entry-scope">HKUDS 开源轻量大模型 Agent Runtime（<strong>50K+ GitHub Stars</strong>）核心维护者，负责核心 Harness 架构、上下文与记忆管理、并发与权限边界、推理成本优化及控制面演进，参与产品决策与社区维护，维护 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a>。</p>
    <ul class="resume-highlights">
      <li><strong>上下文成本与会话存储</strong>：设计 MCP 按需工具发现压缩常驻 Schema 开销；设计同会话尾追加摘要（保工具定义与前缀复用热 Prefix Cache）及缓存过期前空闲预压缩，跨窗口降级按工具调用边界滚动压缩并原子提交 Checkpoint；将分散日志统一收口至 SQLite 会话存储，实现原文落盘、冷启动增量回放与大规模会话高效检索。</li>
      <li><strong>并发控制、权限边界与小核心架构</strong>：将独立 Subagent 统一收归为 <code>AgentLoop</code> 上的可提升后台会话，简化多 Agent 并发与生命周期模型，在高频社区迭代中把控小核心架构边界；设计单会话执行/停机模型 <code>SessionInbox</code>（以轻量 TLA+ 模型校验停机交接竞态）与跨 Provider 熔断，接入 ACP；主导渠道准入与 SSRF 网络出口防护，参与审阅并维护不可信输入隔离、工作区读写限制与 <code>bwrap</code>/<code>seatbelt</code> OS 沙箱边界。</li>
      <li><strong>异步记忆、Skills 与长程运行</strong>：复用预压缩摘要驱动无向量库 <code>Dream</code> 异步记忆与渐进式 Wiki，同管线抽取跨会话工作流去重沉淀为 Skills，不膨胀常驻上下文积累可复用经验；定义 Long-Horizon Goal 单次持续 ReAct 运行，支持跨压缩保持目标、运行中追加指令纠偏与同会话编辑重发。</li>
      <li><strong>多会话控制面与 WebUI</strong>：负责多会话控制台交互架构（总览、多窗格工作区与多 Gateway 切换），确立前端状态与网关写操作分离及流式断连恢复协议；以 Agent-Native 方式借助 AI 跨栈交付前端实现，守住清晰架构边界。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-experience" aria-labelledby="work-experience-heading">
  <header class="resume-section-heading">
    <h2 id="work-experience-heading">工作经历</h2>
  </header>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>安全技术企业｜机器学习工程师</h3>
      <div class="resume-entry-meta"><time datetime="2025">2025 — 至今</time><span class="resume-badge">SECURITY</span></div>
    </header>
    <p class="resume-entry-scope">负责恶意样本自动逆向 Agent、静动态分析基础设施与恶意代码检测模型的架构设计与落地交付。</p>
    <ul class="resume-highlights">
      <li><strong>自动逆向 Agent</strong>：基于 <code>nanobot</code> 底座发起并落地二进制逆向专用 Agent，接入样本分析平台与即时通讯协作渠道，调度静动态 MCP 交叉验证反汇编地址与沙箱行为日志，将原本天级人力初筛转为可规模化自动分析（<strong>数小时</strong>产出可追溯初筛报告供安全分析团队日常使用）；依托前缀缓存与上下文压缩支撑单任务累计千万级 Token（<strong>KV Cache 命中 95%+</strong>），以 OS 进程权限隔离与执行前审计保障无人值守运行不误伤宿主。</li>
      <li><strong>动态沙箱集群与反编译工具链</strong>：基于反检测 QEMU/KVM 搭建多节点动态沙箱集群 MCP，结合三层 <code>qcow2</code> 薄盘与内存快照实现<strong>秒级回滚</strong>，打通免改客户机的透明代理真网抓包链；负责静态反编译 MCP 并发化改造，以多项目锁隔离与按需反汇编解决子进程管道死锁及单连接断开误停全局后端问题。</li>
      <li><strong>检测模型换代与量化</strong>：负责恶意代码检测模型由传统树模型换代为 Transformer（数千万 32-bit 哈希 16-bit 拆分 + <code>stride=2 Conv1d</code> 合并表征）并经 ONNX INT8 量化交付低资源推理，将单模型压至 <strong>10 MB 级（体积缩小逾 70%）</strong>，千万级裸模型基准上<strong>误报率下降超一个数量级、召回率提升十余个百分点</strong>。</li>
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

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>LLM Agent</h3><p>Python/asyncio、Agent Harness、Tool Use/MCP、ACP、KV/Prefix Cache、上下文压缩、Skills、SQLite</p></article>
    <article><h3>控制面与交互</h3><p>多会话工作台设计、前后端状态/协议分离、流式断连恢复、Agent-Native 跨栈研发</p></article>
    <article><h3>系统与安全</h3><p>Linux、C/C++、OS 进程权限隔离、QEMU/KVM 沙箱与内存快照、透明代理抓包、死锁与内存排查</p></article>
    <article><h3>机器学习</h3><p>PyTorch、Transformer、ONNX INT8 量化与低资源推理、时序与视觉模型训练</p></article>
  </div>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
