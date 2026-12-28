# CYS301 数字取证练习

用一条可以复查的发现，走完从读题到证据记录的流程。适合允许使用 AI 的学习活动。正式考试与作业遵守各自规则。

**[打开完整 Agent 提示词](Agent.md)**　·　[下载公开资料 ZIP](https://github.com/zehouzhang0-lang/cys301-forensics-practice/archive/refs/heads/main.zip)　·　[教师讲义](lectures)　·　[空白表格](forms)

## 用浏览器逐步练习

请先[下载公开版 ZIP](https://github.com/zehouzhang0-lang/cys301-forensics-practice/archive/refs/heads/main.zip)，解压后双击 **Guide.html**。你可以在左边选择练习路线，再按照右边的中文说明和蓝框示意图操作。每一步都列出了检查方法和找不到按钮时的处理办法。网页默认联网优先，也可完全离线查看。页面不会自动连接你的软件。

如果你想生成针对这次题目的操作页，请将 [Agent.md](Agent.md) 和允许分享的练习题交给新的 Agent。它会先清点能读取的材料，再用 [Guide.html](Guide.html) 作为样板生成新文件。只交给它提示词时，能读取哪些课件取决于它的实际网络及文件权限。

如果想在中途改用后台处理，请选择“交给 Agent 后台完成”，再将接手单发给 Agent。它需要可用的无界面 MCP 接口和相应授权，才能在不接管鼠标和键盘的情况下运行。你也可以让它只复核已有结果。页面上的进度只反映你手动核对的步骤。换机或关闭网页前请下载接手单。

## 第一次使用

将 [Agent.md](Agent.md) 交给助手，提供本次练习的完整题面和允许分享的材料。选择一句开始。

| 模式 | 直接复制给助手 |
|---|---|
| 零基础跟练 | 我是第一次用这些工具。请把题目拆好，每轮只给一个操作，告诉我点哪里、看哪一项，等我回结果再继续。 |
| 获准代办 | 这是允许 AI 的练习。请在授权工作副本上完成能实际完成的任务，交付文件和依据，列清没有完成的部分，再带我逐项复查和修改。请勿代签或提交。 |
| 独立复核 | 请从我的每句结论反查证据，优先指出影响最大的三处问题。标明位置、缺口和最小改法，保留原始观察。 |

## 按任务找材料

| 要做的事 | 先读 | 实际验收 |
|---|---|---|
| 理解任务与实验条件 | [课程路线](lectures/01-Pathways.pptx) · [环境](lectures/02-Lab-Prerequisites.pptx) · [Lab 2](lectures/Lab-2.md) | 说清授权对象、源和目标 |
| 采集与校验 | [W03](lectures/W03-Disk-Imaging.pptx) · [Labs 3–4](lectures/W05-Labs-3-4.docx) · [Linux](lectures/Linux-imaging.md) | 同算法、同范围核验并检查读错 |
| Windows 线索 | [Lab 8A](lectures/Lab-8A.md) · [Registry](lectures/Registry-Fundamentals.md) · [命令表](lectures/Commands.docx) | 回到指定镜像内对应用户和原路径 |
| 证据关联 | [W13](lectures/W13-Conjunction.pptx) | 记录时区、独立来源、反证与未知 |
| 记录与报告 | [经手角色](lectures/Chain-of-Custody-Roles.docx) · [证据表](forms/Lab6-Evidence-Form.docx) · [交接表](forms/Lab7-Chain-of-Custody.docx) | 从题号回到证据和实际交接 |

没有练习盘时可以用 W13 第 25–30 张的合成记录练习时间关联，做完第 37–38 张再看第 39 张。已有镜像可以从提示词第 09 节开始，另核第 08 节的收件校验。需要实际采集时先完成第 06 节的设备确认。

## 公开范围

本仓库单独整理已获准公开的课程讲义、教学摘录、自编指导和空白表格。原课件权利归原作者或权利人，Lab 6、7 为依据课堂字段重制的练习空表。少数讲义为移除个人设备信息、截图和受限分享入口的文字节选。详细点击路径为学习建议，实际界面和本次题面优先。

不含个人笔记、签字或提交包、考核题纸、课内网盘分享地址、案件、镜像、抓包、脚本和安装程序。请将表格复制到独立工作区，切勿将作答、原始数据或个人记录提交到公开仓库。
