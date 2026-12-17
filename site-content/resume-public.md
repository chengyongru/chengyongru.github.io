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
    <p class="resume-entry-scope">HKUDS 轻量 Agent Runtime（<strong>50K+ Stars</strong>），纯自研核心，支持 WebUI/CLI 及微信/飞书/Slack 等 19 个 IM 渠道与 30+ 模型，承担全仓约半数核心开发与 PR 评审合入，维护 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a>。</p>
    <ul class="resume-highlights">
      <li><strong>上下文管理、缓存优化与长期记忆</strong>：设计不破坏 Prefix Cache 的尾追加摘要压缩、缓存过期前空闲预压缩及按工具调用边界的跨窗口滚动压缩，配合 MCP Tool Search 控制长程 Token 成本。基于同一套对话摘要实现无向量库的后台长期记忆抽取与 Skills 复用。</li>
      <li><strong>长程任务、多 Agent 协同与多模型容错</strong>：支持复杂长任务跨多轮压缩持续追踪目标、断点恢复与运行中追加指令纠偏。统一主对话与子 Agent 的运行和持久化机制，子 Agent 异步并发执行，支持随时切回前台接管。封装 30+ 模型在 Tool Calling、流式输出与推理字段上的协议差异，实现超时、限流与异常截断的自动 Failover 与熔断。</li>
      <li><strong>多会话 WebUI、流式通信与状态一致性验证</strong>：负责多会话 WebUI 工作台与 WebSocket 流式通信架构，解决断线重连、多会话并发切换与任务取消时的消息丢失和状态错乱。建立十余组 TLA+ 状态机模型（TLC 单组最高穷举 <strong>47 万+ 状态</strong>）并在客户端代码自动回放验证，保障前后端状态一致。</li>
      <li><strong>代码执行沙箱与工具权限安全</strong>：维护 Linux <code>bwrap</code> 与 macOS <code>seatbelt</code> 命令沙箱、工作区读写限制及 JSON Schema 参数校验。主导全渠道默认拒绝鉴权、DM Pairing 与 SSRF 防护，防范 Prompt Injection 导致的越权与内网探测。</li>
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
    <p class="resume-entry-scope">主导检测引擎从数据、选型、训练 Infra 到低资源部署的全链路换代，以及自动逆向 Agent 与动态沙箱建设。</p>
    <ul class="resume-highlights">
      <li><strong>自动逆向 Agent</strong>：基于 <code>nanobot</code> 发起并实现二进制逆向 Agent，接入样本分析平台与即时通讯渠道，多轮调度反编译与动态沙箱 MCP 工具交叉验证汇编地址与行为日志，将天级人力初筛压至<strong>数小时</strong>自动产出报告供安全团队定性。单任务累计处理<strong>数千万 Token（KV Cache 命中 95%+）</strong>，配合进程权限隔离与执行前审计保障无人值守安全。</li>
      <li><strong>动态沙箱集群与反编译 MCP 工具链</strong>：基于反检测 QEMU/KVM 搭建多节点动态沙箱集群 MCP，利用三层 <code>qcow2</code> 薄盘实现<strong>秒级内存快照回滚</strong>，配置免改虚拟机的透明代理真网抓包。主导静态反编译 MCP 并发改造，以多项目锁隔离与按需反汇编解决高并发子进程管道死锁。</li>
      <li><strong>检测引擎全链路研发与训练 Infra</strong>：主导从大规模数据整理、模型选型设计、训练加速到低资源 CPU 部署的全链路换代。面向严格包体与纯 CPU 扫描性能约束，以 16-bit 哈希拆分（65K 词表）+ <code>stride=2 Conv1d</code> + 轻量 Transformer 与 INT8/ONNX Runtime 协同设计攻克近亿维词表瓶颈，单模型控至 <strong>10 MB 级（体积缩逾 70%）</strong>替代传统树模型，千万级样本基准上<strong>误报率下降超一个数量级、召回率提升十余个百分点</strong>。搭建 Parquet/Arrow <code>mmap</code> 零拷贝、PyTorch Lightning 与私有 WandB 训练评测 Infra，百万样本单 Epoch 由<strong>十余小时缩至半小时级</strong>。</li>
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

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>Agent 架构</h3><p>Python/asyncio、Agent Runtime、Context Engineering、KV Cache、Tool Calling / MCP、Multi-Agent</p></article>
    <article><h3>服务与验证</h3><p>WebSocket 流式通信、多模型适配与容错路由、断线重连与状态同步、多会话 WebUI、TLA+/TLC 形式化验证</p></article>
    <article><h3>沙箱与系统</h3><p>Linux、C/C++、进程与虚拟化沙箱（bwrap/seatbelt/QEMU-KVM）、权限与 SSRF 防护、死锁与内存排查</p></article>
    <article><h3>模型与 Infra</h3><p>PyTorch Lightning、Transformer、模型压缩与低资源 CPU 推理优化、Arrow <code>mmap</code>/Parquet 管线、WandB</p></article>
  </div>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
