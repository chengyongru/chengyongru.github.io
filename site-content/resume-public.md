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

<section class="resume-section resume-experience" aria-labelledby="engineering-experience-heading">
  <header class="resume-section-heading">
    <h2 id="engineering-experience-heading">核心工程经历</h2>
  </header>
  <article class="resume-entry resume-entry-featured">
    <header class="resume-entry-header">
      <h3><a href="https://github.com/HKUDS/nanobot" target="_blank" rel="noopener noreferrer">nanobot</a>｜核心维护者</h3>
      <div class="resume-entry-meta">
        <time datetime="2026">2026 — 至今</time>
        <span class="resume-badge">MAINTAINER</span>
      </div>
    </header>
    <p class="resume-entry-scope">开源轻量 Agent Runtime（50K+ GitHub Stars）核心维护者，负责核心 Harness 运行时、SQLite 会话存储与 WebUI/TUI 的产品技术演进及社区 PR 审阅，累计合入 950+ PR、审阅 370+ 社区 PR，维护 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a>。</p>
    <ul class="resume-highlights">
      <li><strong>Token 效率、上下文与存储架构</strong>：围绕降低长对话重复读取成本，设计 <a href="https://github.com/HKUDS/nanobot/pull/6824" target="_blank" rel="noopener noreferrer">MCP 按需工具发现</a>压缩常驻工具 Schema 开销，设计保持静态前缀复用 Prefix Cache 的<a href="https://github.com/HKUDS/nanobot/pull/5172" target="_blank" rel="noopener noreferrer">分层压缩</a>与 <a href="https://github.com/HKUDS/nanobot/pull/5694" target="_blank" rel="noopener noreferrer">Summary Checkpoint 回放</a>；设计统一 <a href="https://github.com/HKUDS/nanobot/pull/6336" target="_blank" rel="noopener noreferrer">SQLite 会话存储</a>替代分散日志，建立<a href="https://github.com/HKUDS/nanobot/pull/7014" target="_blank" rel="noopener noreferrer">覆盖索引</a>（千条会话冷查 3,123 ms → 42 ms）、冷启动<a href="https://github.com/HKUDS/nanobot/pull/7070" target="_blank" rel="noopener noreferrer">未归档后缀增量加载</a>与<a href="https://github.com/HKUDS/nanobot/pull/6842" target="_blank" rel="noopener noreferrer">按内存计量的快照缓存</a>。</li>
      <li><strong>多会话 WebUI 与注意力协同</strong>：负责 nanobot WebUI 的交互设计与前端实现，降低多任务并行时的切窗与进度跟踪开销：设计<a href="https://github.com/HKUDS/nanobot/pull/6761" target="_blank" rel="noopener noreferrer">总览页、多窗格工作区</a>与<a href="https://github.com/HKUDS/nanobot/pull/6950" target="_blank" rel="noopener noreferrer">跨设备同步</a>的<a href="https://github.com/HKUDS/nanobot/pull/6890" target="_blank" rel="noopener noreferrer">活跃会话面板</a>，支持本地与远端多 Gateway 切换；确立<a href="https://github.com/HKUDS/nanobot/pull/6727" target="_blank" rel="noopener noreferrer">前端状态与网关写操作分离</a>架构，设计流式断连恢复及归档等可逆操作的<a href="https://github.com/HKUDS/nanobot/pull/6851" target="_blank" rel="noopener noreferrer">乐观更新与乱序撤销</a>，推进<a href="https://github.com/HKUDS/nanobot/pull/6708" target="_blank" rel="noopener noreferrer">鉴权前置、恢复批处理</a>与<a href="https://github.com/HKUDS/nanobot/pull/6989" target="_blank" rel="noopener noreferrer">流式渲染优化</a>。</li>
      <li><strong>异步记忆、Skills 复用与长程运行</strong>：设计无向量库的 <a href="https://github.com/HKUDS/nanobot/pull/2717" target="_blank" rel="noopener noreferrer">Dream 异步记忆</a>与<a href="https://github.com/HKUDS/nanobot/pull/4477" target="_blank" rel="noopener noreferrer">渐进式 Wiki</a>，同管线抽取跨会话工作流去重沉淀为 <a href="https://github.com/HKUDS/nanobot/pull/3048" target="_blank" rel="noopener noreferrer">Skills</a> 并支持 <a href="https://github.com/HKUDS/nanobot/pull/6821" target="_blank" rel="noopener noreferrer">.agents 技能发现</a>，在不膨胀常驻上下文的前提下沉淀可复用经验；定义 Long-Horizon Goal <a href="https://github.com/HKUDS/nanobot/pull/6538" target="_blank" rel="noopener noreferrer">单次持续 ReAct 运行</a>，支持<a href="https://github.com/HKUDS/nanobot/pull/3042" target="_blank" rel="noopener noreferrer">运行中追加指令</a>与<a href="https://github.com/HKUDS/nanobot/pull/6323" target="_blank" rel="noopener noreferrer">同会话编辑重发</a>。</li>
      <li><strong>并发安全、小核心边界与协议扩展</strong>：设计单会话执行与停机所有权模型 <a href="https://github.com/HKUDS/nanobot/pull/6699" target="_blank" rel="noopener noreferrer">SessionInbox</a> 并用 TLA+ 验证停机并发竞态，建立 <a href="https://github.com/HKUDS/nanobot/pull/5566" target="_blank" rel="noopener noreferrer">Subagent 信号量并发队列</a>与<a href="https://github.com/HKUDS/nanobot/pull/3756" target="_blank" rel="noopener noreferrer">跨 Provider 失败熔断</a>；把控高频社区迭代下的小核心边界，在 Python/前端 CI 建立<a href="https://github.com/HKUDS/nanobot/pull/6166" target="_blank" rel="noopener noreferrer">静态导入边界检查</a>与<a href="https://github.com/HKUDS/nanobot/pull/6999" target="_blank" rel="noopener noreferrer">模块级变更测试筛选</a>，接入本地 <a href="https://github.com/HKUDS/nanobot/pull/7050" target="_blank" rel="noopener noreferrer">ACP</a>。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>安全技术企业｜机器学习工程师</h3>
      <div class="resume-entry-meta"><time datetime="2025">2025 — 至今</time><span class="resume-badge">SECURITY</span></div>
    </header>
    <p class="resume-entry-scope">负责恶意样本自动逆向 Agent、静动态分析基础设施与恶意代码检测模型的架构设计与落地交付。</p>
    <ul class="resume-highlights">
      <li><strong>自动逆向 Agent</strong>：主动发起并从零交付二进制逆向专用 Agent，接入样本分析平台与即时通讯协作渠道，支撑单任务数千万 Token、连续运行数小时并输出附带反汇编地址与动态日志的可追溯初筛报告，替代约 2 天人工初筛供安全分析团队日常使用；建立操作系统进程 ACL 权限隔离，防止 Agent 清理卡死子进程时误停宿主服务。</li>
      <li><strong>动态沙箱集群与反编译工具链</strong>：从零搭建多节点 KVM 动态沙箱集群 MCP，基于三层 <code>qcow2</code> 薄盘与内存快照实现秒级回滚，打通免改客户机的透明代理真网明文抓包链（并定位修复模拟网络降权端口失效）；负责静态反编译 MCP 并发化改造，设计多项目锁隔离与按需反汇编，解决子进程管道死锁及单连接断开误停全局后端问题。</li>
      <li><strong>检测模型换代与仿冒样本识别</strong>：负责检测模型由传统树模型换代为 <strong>Transformer</strong>：设计数千万规模 32-bit 哈希的 16-bit 拆分 + 一维卷积词表压缩，结合类别平衡损失、对抗训练与 ONNX INT8 量化交付低资源环境推理；负责伪装样本检测，推翻小样本黑盒分类路线，建立基于多版本白样本库的图标视觉特征、内置代码字符串与数字签名一致性判定方案，跨版本留出集保持零误报与高检出。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>Agent Harness</h3><p>Python/asyncio、SQLite、Prefix Cache 与上下文压缩、按需工具发现、异步记忆与 Skills、MCP、ACP</p></article>
    <article><h3>前端与交互</h3><p>TypeScript、React、多会话 WebUI、流式状态同步、乐观更新与冷启动优化</p></article>
    <article><h3>系统与安全</h3><p>C/C++、KVM/QEMU 沙箱与内存快照、透明代理抓包、进程 ACL 隔离、死锁与内存排查</p></article>
    <article><h3>机器学习</h3><p>PyTorch、Transformer、多示例学习、弱监督降噪、ONNX INT8 量化与端侧部署</p></article>
  </div>
</section>

<section class="resume-section resume-earlier-experience" aria-labelledby="earlier-experience-heading">
  <header class="resume-section-heading">
    <h2 id="earlier-experience-heading">过往工作经历</h2>
  </header>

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

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
