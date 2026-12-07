---
title: "Cheng Yongru"
resumeSubtitle: "AI Agent 系统工程师｜nanobot（50K+ Stars）核心维护者"
type: "resume"
layout: "single"
url: "/resume/public/"
resumeLanguage: "zh-CN"
alternateResumeLabel: "算法版"
alternateResumeURL: "/resume/public/algo/"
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
        <time datetime="2026-02">2026 年 2 月 — 至今</time>
        <span class="resume-badge">MAINTAINER</span>
      </div>
    </header>
    <p class="resume-entry-scope">开源轻量 Agent Runtime（50K+ GitHub Stars）核心维护者，参与主导架构演进与特性取舍并拥有独立 PR 合入权；累计贡献 <strong>1,700+ Commits</strong>、合入 <strong>1,000+ PR</strong>、审阅 <strong>370+ 社区 PR</strong>，维护 <a href="https://nanobot.wiki" target="_blank" rel="noopener noreferrer">nanobot.wiki</a> 与开发者生态（<a href="https://x.com/chengyongru" target="_blank" rel="noopener noreferrer">X @chengyongru</a>）。</p>
    <ul class="resume-highlights">
      <li><strong>分层上下文压缩与状态续接</strong>：主导<a href="https://github.com/HKUDS/nanobot/pull/5172" target="_blank" rel="noopener noreferrer">分层压缩机制</a>，按已发送历史与未发送增量切分边界，使摘要请求保持 System Prompt、历史与工具定义前缀一致以复用 <strong>Prefix Cache</strong>（热缓存命中率 <strong>99.28%</strong>）；针对原生加密压缩态设计二次摘要提取反哺记忆，并统一<a href="https://github.com/HKUDS/nanobot/pull/5694" target="_blank" rel="noopener noreferrer">按 Summary Checkpoint 恢复回放</a>，根治巨型历史工具输出回流击穿预算。</li>
      <li><strong>异步记忆（Dream）与技能进化</strong>：主导 <a href="https://github.com/HKUDS/nanobot/pull/2717" target="_blank" rel="noopener noreferrer">Dream 双阶段记忆体系</a>，不引入重型向量库，将会话归档与后台整合解耦（支持版本回滚与自定义规则），并复用同一调度管线实现<a href="https://github.com/HKUDS/nanobot/pull/3048" target="_blank" rel="noopener noreferrer">跨会话工作流抽取与 Skills 去重沉淀</a>。</li>
      <li><strong>长程控制、运行态干预与并发准入</strong>：主导 <strong>Long-Horizon Goal 持久化</strong>解决 ReAct 无工具调用早停；设计<a href="https://github.com/HKUDS/nanobot/pull/3042" target="_blank" rel="noopener noreferrer">运行中指令追加（Mid-Turn Steering）</a>支持执行期动态纠偏并即时生效于下一推理步；重构 <a href="https://github.com/HKUDS/nanobot/pull/5566" target="_blank" rel="noopener noreferrer">Subagent 并发调度</a>，将执行图并行派发与信号量容量准入、排队取消解耦，消除瞬时满载调用失败。</li>
      <li><strong>事件调度、容错观测与性能治理</strong>：设计<a href="https://github.com/HKUDS/nanobot/pull/4591" target="_blank" rel="noopener noreferrer">本地事件触发</a>与<a href="https://github.com/HKUDS/nanobot/pull/4299" target="_blank" rel="noopener noreferrer">定时调度</a>，以持久化队列解耦外部脚本/Webhook 事件与原会话闭环执行；构建<a href="https://github.com/HKUDS/nanobot/pull/3756" target="_blank" rel="noopener noreferrer">跨 Provider 熔断故障转移</a>及<a href="https://github.com/HKUDS/nanobot/pull/5481" target="_blank" rel="noopener noreferrer">调用观测体系</a>；落地<a href="https://github.com/HKUDS/nanobot/pull/6919" target="_blank" rel="noopener noreferrer">闲置词表卸载</a>、<a href="https://github.com/HKUDS/nanobot/pull/7014" target="_blank" rel="noopener noreferrer">覆盖索引会话检索</a>与<a href="https://github.com/HKUDS/nanobot/pull/6999" target="_blank" rel="noopener noreferrer">模块级测试影响分析</a>（精简 65% 用例零回归损失）。</li>
      <li><strong>SDK 宿主契约、MCP 与工作台</strong>：设计 <a href="https://github.com/HKUDS/nanobot/pull/5111" target="_blank" rel="noopener noreferrer">Python SDK 扩展点</a>、<a href="https://github.com/HKUDS/nanobot/pull/4176" target="_blank" rel="noopener noreferrer">生命周期钩子</a>及插件化<a href="https://github.com/HKUDS/nanobot/pull/4908" target="_blank" rel="noopener noreferrer">渠道</a>/<a href="https://github.com/HKUDS/nanobot/pull/3729" target="_blank" rel="noopener noreferrer">工具</a>契约；主导<a href="https://github.com/HKUDS/nanobot/pull/5316" target="_blank" rel="noopener noreferrer">远程 MCP OAuth 接入</a>与热加载、<a href="https://github.com/HKUDS/nanobot/pull/5525" target="_blank" rel="noopener noreferrer">PDF/Office 按需片段检索</a>、<a href="https://github.com/HKUDS/nanobot/pull/5322" target="_blank" rel="noopener noreferrer">多窗格工作台</a>及<a href="https://github.com/HKUDS/nanobot/pull/5358" target="_blank" rel="noopener noreferrer">跨会话协作</a>。</li>
    </ul>
  </article>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>某终端安全厂商｜机器学习工程师</h3>
      <div class="resume-entry-meta"><time datetime="2025-05">2025 年 5 月 — 至今</time><span class="resume-badge">SECURITY</span></div>
    </header>
    <p class="resume-entry-scope">独立负责生产级恶意样本逆向 Agent 平台、MCP 静动态分析工具链与千万级端侧检测模型的架构研发与上线交付。</p>
    <ul class="resume-highlights">
      <li><strong>企业级恶意样本逆向 Agent 运行时</strong>：针对闭源 CLI 固定上下文开销过高与多租户串扰问题，从零自研生产级逆向 Agent 平台（700+ 项自动化测试），打通样本平台异步回调与企业微信流式交互；设计地址级证据链约束与 ATT&amp;CK 结构化校验抑制幻觉，结合“云端规划 + 本地 MoE 执行”异构路由与特征规则编译验误闭环 Skill，自主运行 <strong>2–5 小时</strong>产出定性报告（人工约 <strong>2 天</strong>），支撑安全团队日常样本定性。</li>
      <li><strong>长程缓存稳定化与 OS 级进程保护</strong>：解耦字节级静态身份前缀与动态运行时元数据，配合会话互斥锁 Checkpoint 压缩（超长上下文缩减 <strong>85%+</strong>），在单任务 <strong>40M–50M Token</strong> 长程逆向中达 <strong>97%+（稳定轮次 99.7%）KV Cache 命中率</strong>，插件并行延迟加载使冷启动提速 <strong>9x</strong>；针对 Agent 清理进程误杀宿主且不能粗暴禁用进程管理命令的矛盾，落地 <strong>Windows 进程 DACL（拒绝 PROCESS_TERMINATE）、宿主 PID 注入与执行前落盘审计</strong>三层防护。</li>
      <li><strong>多节点动态沙箱集群与反编译 MCP 改造</strong>：基于定制反检测 QEMU 与三层 <code>qcow2</code> 薄盘快照自建 <strong>5 节点 KVM 并发沙箱集群 MCP</strong>（内存快照回滚 <strong>~12s</strong>、单样本报告 <strong>~40s</strong>），修复假网 DNS 降权失效并设计真网透明代理抓包链（网络行为诱导率 <strong>0 → 100%</strong>），配合分层 JSON MCP 规避数兆报告撑爆上下文；深度改造静态反编译 MCP，根治子进程管道死锁与 SSE 断连误杀全局 JVM 缺陷，剥离冗余向量库并实现多项目锁隔离与按需惰性反汇编。</li>
      <li><strong>千万级端侧检测模型上线与身份矛盾检测</strong>：主导 PE/ELF 检测模型由树模型升级至 <strong>Transformer Encoder</strong>（16-bit 半哈希拆分 + <code>Conv1d</code> 合并破解近亿级特征词表爆炸），经 ONNX INT8 量化压缩 <strong>72%+</strong>（单模型 &lt;10 MB）随终端客户端正式上线，千万级样本基准中<strong>误报率相对降低 94%+（压降至 &lt;1%），召回率提升 13pp+ 至 92%+</strong>；首创伪装安装包跨模态软件身份矛盾检测框架（950+ 正版库），跨版本测试实现 <strong>0 误报、94.9% 召回</strong>。</li>
    </ul>
  </article>
</section>

<section class="resume-section resume-skills-section" aria-labelledby="skills-heading">
  <header class="resume-section-heading"><h2 id="skills-heading">核心技术栈</h2></header>
  <div class="resume-skill-grid">
    <article><h3>Agent Runtime</h3><p>异步执行引擎、Long-Horizon Goal、Mid-Turn Steering、Subagent 准入队列、事件触发、MCP/OAuth、SDK</p></article>
    <article><h3>上下文与记忆</h3><p>前缀缓存稳定化（Prefix Caching）、分层压缩与 Checkpoint 回放、加密压缩态续接、Dream 异步记忆与 Skills</p></article>
    <article><h3>可靠性与沙箱</h3><p>KVM 薄盘快照沙箱集群、项目锁隔离与 JVM/管道死锁治理、Windows 进程 DACL、跨 Provider 熔断、Langfuse</p></article>
    <article><h3>算法与工程语言</h3><p>Python（asyncio）、C/C++；PyTorch、Transformer 序列建模、多示例学习（MIL）、ONNX INT8 端侧量化交付</p></article>
  </div>
</section>

<section class="resume-section resume-earlier-experience" aria-labelledby="earlier-experience-heading">
  <header class="resume-section-heading">
    <h2 id="earlier-experience-heading">过往工作经历</h2>
  </header>

  <article class="resume-entry">
    <header class="resume-entry-header">
      <h3>国内头部通信与终端科技企业｜软件工程师</h3>
      <div class="resume-entry-meta"><time datetime="2024-04">2024 年 4 月 — 2025 年 4 月</time><span class="resume-badge">SYSTEMS</span></div>
    </header>
    <p class="resume-entry-scope">负责大型终端操作系统底层 C++ SDK 的即时通信模块，承担消息收发与严格有序性保证、跨进程通信（IPC）设计，并在缺乏常规检测工具的受限系统环境下定位修复 C++ 内存与文件描述符（FD）泄漏。</p>
  </article>

  <article class="resume-entry resume-entry-compact">
    <header class="resume-entry-header">
      <h3>某工业新能源科技企业｜算法工程师</h3>
      <div class="resume-entry-meta"><time datetime="2023-05">2023 年 5 月 — 2024 年 4 月</time><span class="resume-badge">ALGORITHMS</span></div>
    </header>
    <p class="resume-entry-scope">负责风电运维 TB 级 SCADA 时序数据清洗与特征工程，基于 PyTorch 完成风速/功率预测及叶片缺陷视觉检测模型训练上线。</p>
  </article>
</section>

<section class="resume-section resume-education" aria-labelledby="education-heading">
  <header class="resume-section-heading"><h2 id="education-heading">教育背景</h2></header>
  <article class="resume-education-entry">
    <h3>北京某 211 高校｜全日制本科</h3>
    <time datetime="2019-09">2019 年 9 月 — 2023 年 6 月</time>
  </article>
</section>
