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
    <p class="resume-entry-scope">HKUDS 轻量个人 Agent 运行框架（<strong>50K+ Stars</strong>）。不依赖第三方框架从底层自研，支持 WebUI、CLI 及微信/飞书/Slack 等 19 个渠道接入 OpenAI/Claude/DeepSeek 等 30+ 模型，承担全仓约半数核心开发与社区 PR 评审合入，维护 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a>。</p>
    <ul class="resume-highlights">
      <li><strong>上下文管理、缓存优化与长期记忆</strong>：解决长对话 Token 成本高与上下文超限中断问题。设计不破坏 Prefix Cache 的增量摘要压缩、缓存过期前空闲预压缩，以及模型窗口缩小时按工具调用边界分段滚动压缩，结合 MCP 工具按需加载减少常驻 Token 开销。基于同一套对话摘要实现免向量库的后台长期记忆抽取与 Skills 技能复用。</li>
      <li><strong>长周期任务、多 Agent 协同与多模型容错</strong>：支持复杂长任务跨多轮压缩持续追踪目标、断点恢复（Checkpoint）与运行中追加指令纠偏。统一主对话与后台子 Agent 的运行与持久化机制，子任务异步并行执行且支持随时切到前台人工接管。封装 30+ 模型在 Function Calling、流式输出与推理字段上的协议差异，实现超时、限流与空响应截断的自动熔断切换。</li>
      <li><strong>多会话 WebUI、流式通信与状态一致性验证</strong>：负责浏览器多会话工作台与 WebSocket 实时通信层设计，解决弱网断线重连、多会话并发切换和任务取消时的流式消息丢失与状态错乱问题。建立十余组 TLA+/TLC 形式化状态机模型（单组穷举最高 <strong>47 万+ 状态</strong>）并在真实客户端代码上自动回放验证，保障前后端长连接状态一致。</li>
      <li><strong>代码执行沙箱与工具权限安全</strong>：维护 Linux <code>bwrap</code> 与 macOS <code>seatbelt</code> 命令执行沙箱、工作区读写限制及工具参数 JSON Schema 严格校验。主导全渠道默认拒绝鉴权、聊天内配对审批与 SSRF 防护，防止提示词注入导致的越权访问与内网探测。</li>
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
    <p class="resume-entry-scope">负责大规模安全产品的恶意代码检测引擎换代、无人值守二进制逆向 Agent 及静动态分析集群的设计与上线。</p>
    <ul class="resume-highlights">
      <li><strong>自动逆向 Agent</strong>：基于 <code>nanobot</code> 发起并实现长周期自主逆向 Agent，接入样本分析平台与即时通讯渠道，连续多轮调度反编译与动态沙箱 MCP 工具交叉验证汇编地址和行为日志，将天级人力初筛压缩至<strong>数小时</strong>自动产出分析报告供安全团队定性使用。线上单任务稳定运行<strong>千万级 Token（KV Cache 命中率 95%+）</strong>，结合进程权限隔离与执行前审计保障无人值守安全。</li>
      <li><strong>动态沙箱集群与反编译 MCP 工具链</strong>：基于反检测 QEMU/KVM 搭建多节点动态沙箱集群 MCP 服务，利用三层 <code>qcow2</code> 薄盘与内存快照实现<strong>秒级快速重置</strong>干净环境，配置免改客户机的透明代理真网抓包。主导静态反编译 MCP 并发改造，通过多项目锁隔离与按需反汇编解决高并发调用下的子进程管道死锁问题。</li>
      <li><strong>检测引擎换代与训练加速</strong>：面向纯 CPU 与低内存推理限制，将大规模哈希词表压缩并由传统树模型换代为轻量 Transformer，经 ONNX INT8 量化压至 <strong>10 MB 级（体积缩小逾 70%）</strong>，千万级裸模型基准上<strong>误报率下降超一个数量级、召回率提升十余个百分点</strong>。用 <code>py-spy</code> 定位修复第三方 C++ 二进制解析扩展持 GIL 死循环，并以 Arrow <code>mmap</code> 零拷贝将百万样本单轮训练由<strong>十余小时缩短至半小时级</strong>。</li>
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
    <article><h3>Agent 架构</h3><p>Python/asyncio、自研 Agent Runtime、Context Engineering、KV Cache 优化、Tool Calling / MCP、长期记忆、Multi-Agent</p></article>
    <article><h3>服务与验证</h3><p>WebSocket 流式通信、多模型适配与容错路由、断线重连与状态同步、多会话 WebUI、TLA+/TLC 形式化验证</p></article>
    <article><h3>沙箱与系统</h3><p>Linux、C/C++、代码执行沙箱（bwrap / seatbelt / QEMU-KVM 快照）、工具权限与 SSRF 防护、死锁与内存排查</p></article>
    <article><h3>模型与数据</h3><p>PyTorch、Transformer、ONNX INT8 量化与低资源 CPU 推理、Arrow <code>mmap</code> 高吞吐数据管线</p></article>
  </div>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
