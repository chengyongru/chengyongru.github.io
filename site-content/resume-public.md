---
title: "程泳儒"
resumeSubtitle: "AI Agent 系统工程师｜nanobot 核心维护者"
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
      <h3><a href="https://github.com/HKUDS/nanobot" target="_blank" rel="noopener noreferrer">nanobot</a>｜核心维护者（Core Maintainer）</h3>
      <div class="resume-entry-meta">
        <time datetime="2026">2026 — 至今</time>
        <span class="resume-badge">MAINTAINER</span>
      </div>
    </header>
    <p class="resume-entry-scope">开源轻量 Agent Runtime（50K+ GitHub Stars）核心维护者，参与架构演进、核心机制开发与社区 PR 审阅合入（合入 950+ PR、审阅 370+ 社区 PR），维护 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a>。</p>
    <ul class="resume-highlights">
      <li><strong>复用前缀缓存的分层上下文压缩与状态续接</strong>：设计<a href="https://github.com/HKUDS/nanobot/pull/5172" target="_blank" rel="noopener noreferrer">分层压缩机制</a>，按已发送历史与未发送增量划分边界，使摘要生成请求自身保持 System Prompt、历史消息与工具定义前缀不变以命中 <strong>Prefix Cache</strong>；针对 OpenAI Responses API 等原生压缩返回加密状态、下游无法直接读取的问题，在压缩态上二次提取文本摘要供记忆模块消费；统一<a href="https://github.com/HKUDS/nanobot/pull/5694" target="_blank" rel="noopener noreferrer">从 Summary Checkpoint 恢复回放</a>，避免按固定轮数回溯时将已归档的大体积工具输出重新带回上下文。</li>
      <li><strong>双阶段异步记忆（Dream）与工作流沉淀</strong>：设计并实现 <a href="https://github.com/HKUDS/nanobot/pull/2717" target="_blank" rel="noopener noreferrer">Dream 长期记忆机制</a>，不引入外部向量库，将实时会话归档与后台知识整合解耦（支持增量合并、版本回滚与工作区自定义整理规则）；复用同一后台整合管线实现<a href="https://github.com/HKUDS/nanobot/pull/3048" target="_blank" rel="noopener noreferrer">跨会话重复路径抽取与 Skills 去重合并</a>，避免为技能沉淀单独扩张运行时复杂度。</li>
      <li><strong>长程执行控制、运行态干预与并发准入</strong>：实现 <strong>Long-Horizon Goal 持久化</strong>解决长任务在无工具调用轮次过早终止的问题；设计<a href="https://github.com/HKUDS/nanobot/pull/3042" target="_blank" rel="noopener noreferrer">运行中指令追加（Mid-Turn Steering）</a>，支持任务执行中途注入补充约束并在下一推理步生效；重构 <a href="https://github.com/HKUDS/nanobot/pull/5566" target="_blank" rel="noopener noreferrer">Subagent 并发调度</a>，分离同批并行发起与信号量容量准入控制，超额任务交由生命周期队列排队与取消，避免瞬时满载在工具入口直接失败。</li>
      <li><strong>多模型软故障容错与宿主扩展架构</strong>：设计<a href="https://github.com/HKUDS/nanobot/pull/3756" target="_blank" rel="noopener noreferrer">跨 Provider 故障转移与熔断机制</a>（除异常状态码外拦截空响应截断等软故障）及持久化队列驱动的<a href="https://github.com/HKUDS/nanobot/pull/4591" target="_blank" rel="noopener noreferrer">本地事件触发</a>；构建 <a href="https://github.com/HKUDS/nanobot/pull/5111" target="_blank" rel="noopener noreferrer">Python SDK 扩展接口</a>、<a href="https://github.com/HKUDS/nanobot/pull/4176" target="_blank" rel="noopener noreferrer">运行生命周期钩子</a>及自注册插件化<a href="https://github.com/HKUDS/nanobot/pull/4908" target="_blank" rel="noopener noreferrer">渠道</a>/<a href="https://github.com/HKUDS/nanobot/pull/3729" target="_blank" rel="noopener noreferrer">工具</a>契约，支持宿主系统无侵入注入上下文与扩展能力。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>安全技术企业｜机器学习工程师</h3>
      <div class="resume-entry-meta"><time datetime="2025">2025 — 至今</time><span class="resume-badge">SECURITY</span></div>
    </header>
    <p class="resume-entry-scope">负责内部恶意样本自动逆向分析 Agent、静动态分析底层基础设施及恶意代码检测模型的研发交付。</p>
    <ul class="resume-highlights">
      <li><strong>长耗时恶意样本自动逆向 Agent</strong>：自研面向复杂二进制逆向的 Agent 运行时；针对多轮逆向易产生归因幻觉与单样本数千万 Token 推理成本过高问题，约束每项恶意能力结论绑定反汇编地址或动态行为证据，并采用“云端大模型规划定性 + 本地部署模型执行确定性子任务”分工，将原本需人工约 2 天的逆向初筛压缩至数小时内自主完成，供安全分析团队日常使用。</li>
      <li><strong>长会话前缀缓存锁定与宿主进程权限隔离</strong>：分离静态系统指令前缀与每轮动态运行时元数据，配合带会话互斥锁的可回放 Checkpoint 压缩（防止自动与手动压缩并发冲突覆盖游标），在数千万 Token 规模的长程逆向任务中维持高比例 KV Cache 命中率；针对 Agent 需保留清理卡死辅助进程能力、用命令字符串黑名单会误伤正常功能而放开又易误停宿主服务的问题，在操作系统权限层限制宿主进程被外部终止（进程 ACL），配合宿主 PID 注入与执行前同步落盘审计。</li>
      <li><strong>KVM 动态沙箱集群与反编译 MCP 并发死锁治理</strong>：基于三层 <code>qcow2</code> 薄盘叠加与运行态内存快照搭建多节点并发 KVM 沙箱集群 MCP（内存快照秒级回滚），排查修复模拟网络环境降权后特权端口静默失效问题，并设计免改客户机的透明重定向真网代理与双向明文抓包链路；改造静态反编译 MCP 服务，定位修复反编译子进程输出占满管道缓冲区导致的父子进程死锁，以及长连接单会话断开触发后端全局运行时终止的问题，改为协议感知的生命周期管理、多项目锁隔离与按需函数反汇编。</li>
      <li><strong>高基数二进制序列建模与伪装样本身份矛盾核验</strong>：将数千万规模的 32-bit 二进制分块哈希拆分为 16-bit 高低位子块并经一维卷积还原局部语义以控制词表膨胀，基于 <strong>Transformer Encoder</strong> 建模跨区段依赖，结合类别平衡损失、对抗训练与 ONNX INT8 量化交付低资源环境推理；针对伪装样本在小样本下直接训练黑盒分类器严重过拟合外壳且要求极低误报的问题，重构为“样本外显声称身份（视觉结构、内部代码字符串分布）与数字签名真实身份”的跨模态矛盾核验，在跨版本留出验证集上保持零误报与高检出。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>Agent Runtime</h3><p>异步执行循环、Long-Horizon Goal、Mid-Turn Steering、Subagent 容量准入调度、事件队列、SDK 契约</p></article>
    <article><h3>上下文与记忆</h3><p>前缀缓存复用（Prefix Caching）、分层上下文压缩与 Checkpoint 回放、加密压缩态续接、Dream 异步记忆与 Skills</p></article>
    <article><h3>系统与安全边界</h3><p>KVM 薄盘快照沙箱集群、透明代理抓包链、项目锁隔离与管道死锁排查、进程权限隔离（ACL）、跨 Provider 熔断</p></article>
    <article><h3>机器学习与语言</h3><p>Python（asyncio）、C/C++；PyTorch、Transformer 判别建模、多示例学习（MIL）、ONNX INT8 量化推理部署</p></article>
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
    <p class="resume-entry-scope">负责客户端基础通信 C++ SDK 开发，承担即时消息收发链路、消息时序一致性与跨进程通信（IPC）实现，通过日志埋点与代码审计排查修复 C++ 内存与文件描述符（FD）泄漏问题。</p>
  </article>

  <article class="resume-entry resume-entry-compact">
    <header class="resume-entry-header">
      <h3>数据智能企业｜算法工程师</h3>
      <div class="resume-entry-meta"><time datetime="2023">2023 — 2024</time><span class="resume-badge">ALGORITHMS</span></div>
    </header>
    <p class="resume-entry-scope">处理 TB 级设备传感器时序数据，基于 PyTorch 完成多变量时序预测及巡检图像缺陷检测模型的训练部署。</p>
  </article>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
