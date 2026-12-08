---
title: "Cheng Yongru"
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
    <p class="resume-entry-scope">开源轻量 Agent Runtime（50K+ GitHub Stars）核心维护者，参与架构迭代、功能开发与社区 PR 审阅合入（合入 950+ PR、审阅 370+ 社区 PR），维护 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a>。</p>
    <ul class="resume-highlights">
      <li><strong>分层上下文压缩与状态续接</strong>：设计<a href="https://github.com/HKUDS/nanobot/pull/5172" target="_blank" rel="noopener noreferrer">分层压缩机制</a>，按已发送历史与未发送增量划分边界，使摘要请求保持 System Prompt、历史与工具定义前缀一致以复用 <strong>Prefix Cache</strong>（测试集热缓存命中率 99.28%）；兼容 Provider 原生加密压缩态并二次提取文本摘要供记忆模块消费，统一<a href="https://github.com/HKUDS/nanobot/pull/5694" target="_blank" rel="noopener noreferrer">从 Summary Checkpoint 恢复回放</a>以避免历史大体积工具输出回流超出上下文预算。</li>
      <li><strong>异步长期记忆（Dream）与技能沉淀</strong>：设计并实现 <a href="https://github.com/HKUDS/nanobot/pull/2717" target="_blank" rel="noopener noreferrer">Dream 双阶段记忆机制</a>，不依赖外部向量库，将会话归档与后台知识整理分开执行（支持版本回滚与工作区自定义规则），并复用该调度管线实现<a href="https://github.com/HKUDS/nanobot/pull/3048" target="_blank" rel="noopener noreferrer">跨会话重复流程抽取与 Skills 去重合并</a>。</li>
      <li><strong>长程任务控制、运行态干预与并发调度</strong>：实现 <strong>Long-Horizon Goal 持久化</strong>处理 ReAct 循环无工具调用早停问题；设计<a href="https://github.com/HKUDS/nanobot/pull/3042" target="_blank" rel="noopener noreferrer">运行中指令追加（Mid-Turn Steering）</a>，支持长任务执行期间动态补充上下文并作用于后续推理步；调整 <a href="https://github.com/HKUDS/nanobot/pull/5566" target="_blank" rel="noopener noreferrer">Subagent 并发队列</a>，分离同批并行发起与信号量并发上限控制，超额任务进入生命周期队列排队并支持取消。</li>
      <li><strong>事件触发调度、容错路由与性能整理</strong>：实现<a href="https://github.com/HKUDS/nanobot/pull/4591" target="_blank" rel="noopener noreferrer">本地事件触发</a>与<a href="https://github.com/HKUDS/nanobot/pull/4299" target="_blank" rel="noopener noreferrer">定时任务</a>，通过持久化队列连接外部脚本/Webhook 事件与原会话执行；完成<a href="https://github.com/HKUDS/nanobot/pull/3756" target="_blank" rel="noopener noreferrer">跨 Provider 故障转移与熔断</a>及<a href="https://github.com/HKUDS/nanobot/pull/5481" target="_blank" rel="noopener noreferrer">模型调用观测</a>（统计 Token、缓存命中与耗时，不落盘正文）；落地<a href="https://github.com/HKUDS/nanobot/pull/6919" target="_blank" rel="noopener noreferrer">闲置词表卸载</a>、<a href="https://github.com/HKUDS/nanobot/pull/7014" target="_blank" rel="noopener noreferrer">覆盖索引会话列表查询</a>与<a href="https://github.com/HKUDS/nanobot/pull/6999" target="_blank" rel="noopener noreferrer">模块级测试影响分析</a>。</li>
      <li><strong>SDK 扩展点、MCP 接入与工作台</strong>：设计 <a href="https://github.com/HKUDS/nanobot/pull/5111" target="_blank" rel="noopener noreferrer">Python SDK 扩展接口</a>、<a href="https://github.com/HKUDS/nanobot/pull/4176" target="_blank" rel="noopener noreferrer">生命周期钩子</a>及插件化<a href="https://github.com/HKUDS/nanobot/pull/4908" target="_blank" rel="noopener noreferrer">渠道</a>/<a href="https://github.com/HKUDS/nanobot/pull/3729" target="_blank" rel="noopener noreferrer">工具</a>注册机制；完成<a href="https://github.com/HKUDS/nanobot/pull/5316" target="_blank" rel="noopener noreferrer">远程 MCP OAuth 接入</a>与工具热加载、<a href="https://github.com/HKUDS/nanobot/pull/5525" target="_blank" rel="noopener noreferrer">PDF/Office 按需片段检索</a>、<a href="https://github.com/HKUDS/nanobot/pull/5322" target="_blank" rel="noopener noreferrer">多窗格 WebUI 工作台</a>及<a href="https://github.com/HKUDS/nanobot/pull/5358" target="_blank" rel="noopener noreferrer">跨会话消息协作</a>。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>安全技术企业｜机器学习工程师</h3>
      <div class="resume-entry-meta"><time datetime="2025">2025 — 至今</time><span class="resume-badge">SECURITY</span></div>
    </header>
    <p class="resume-entry-scope">负责内部恶意样本自动分析 Agent、静动态逆向 MCP 工具链及恶意代码检测模型的开发与落地。</p>
    <ul class="resume-highlights">
      <li><strong>恶意样本自动逆向分析 Agent</strong>：开发内部自动分析 Agent 运行时，对接任务平台异步回调与内部 IM 流式交互，按用户隔离工作区与会话；要求能力判定附带地址或偏移证据并结合本地 ATT&amp;CK 数据校验以减少幻觉，采用“云端模型规划 + 本地轻量模型执行子任务”控制长任务开销，单次连续运行数小时输出初筛分析报告，供安全分析团队日常使用。</li>
      <li><strong>长任务缓存优化与宿主进程保护</strong>：拆分固定静态系统前缀与动态运行时元数据，配合带会话锁的 Checkpoint 压缩，在数千万 Token 规模的长任务中维持高比例 KV Cache 命中率，并通过插件延迟加载显著缩短冷启动耗时；为避免 Agent 清理残留进程时误停宿主服务、同时保留其管理辅助进程的能力，补充系统进程终止权限隔离（ACL）、宿主 PID 注入与工具执行前日志落盘。</li>
      <li><strong>动态沙箱集群与静态反编译 MCP</strong>：基于三层 <code>qcow2</code> 薄盘快照搭建多节点 KVM 并发沙箱集群并封装为 MCP 服务（内存快照秒级回滚），修复模拟环境 DNS 降权绑定问题并配置真网透明代理抓包链路，配合分层 JSON 读取 MCP 避免数兆沙箱报告撑满上下文；改造静态反编译 MCP 服务，修复子进程管道阻塞死锁与长连接会话断开误停后端运行时问题，移除冗余向量库依赖并改为按项目锁隔离与按需反汇编。</li>
      <li><strong>二进制检测模型与伪装样本一致性核验</strong>：将高基数二进制分块哈希特征拆分为低位子块并经一维卷积局部合并以控制词表规模，基于 <strong>Transformer Encoder</strong> 建模跨区段依赖，结合类别平衡损失、对抗训练与 ONNX INT8 量化交付低资源环境推理；针对伪装样本在小样本下直接训练分类器易过拟合问题，构建多版本白样本特征库，通过视觉特征、内部字符串分布与签名信息交叉核验识别仿冒样本。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>Agent Runtime</h3><p>异步执行循环、Long-Horizon Goal、Mid-Turn Steering、Subagent 排队调度、事件触发、MCP/OAuth、SDK</p></article>
    <article><h3>上下文与记忆</h3><p>前缀缓存复用（Prefix Caching）、分层上下文压缩与 Checkpoint 回放、加密压缩态续接、Dream 异步记忆与 Skills</p></article>
    <article><h3>可靠性与沙箱</h3><p>KVM 薄盘快照沙箱集群、项目锁隔离与管道阻塞排查、进程权限隔离（ACL）、跨 Provider 熔断、Langfuse</p></article>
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
    <p class="resume-entry-scope">处理 TB 级设备传感器时序数据并构建多维特征，基于 PyTorch 完成多变量时序预测及巡检图像缺陷检测模型的训练部署。</p>
  </article>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>211 高校｜全日制本科</h3>
    <time datetime="2019">2019 — 2023</time>
  </article>
</section>
