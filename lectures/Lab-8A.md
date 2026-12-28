# Lab 8A · Capturing and Examining the Registry

> 课堂节选。已去除截图、涉及敏感文件的采集选项及外站处理步骤。只在获准目标上操作，优先分析教师已提供的离线 Hive。FTK 的 Obtain Protected Files 指向当前电脑。文中图示引用指课堂原件。

## What You Need

A Windows machine with Autopsy installed.

## 先核对注册表来源

教师提供独立 Hive 文件夹时，先核验来源、文件清单与摘要，分析工作副本。题目给整盘镜像时应按镜像类型导入，定位目标系统的 Hive。

The "Obtain System Files" box opens. Notice the Warning at the top of this box. You are obtaining data from your own computer, not from an evidence image. At least one forensic examiner actually went to court and submitted data accidentally gathered from his own forensic workstation by ignoring this warning.

## Analyzing the Registry Image with Autopsy

Launch Autopsy.

## Creating a New Case

From the Autopsy menu bar, click the "New Case" button. Enter a Case Name of Registry.

Click the Next button.

Click the Finish button.

## Importing the Registry Image

In the Add Data Source, at step 1. Select Host, click the Next button.

At step 2. Select Data Source Type, click "Logical Files". Click the Next button.

At step 3. Select Data Source, click the Add button. Navigate to your desktop. Click the Registry_Image folder and click Select. Click the Next button.

At step 4. Configure Ingest, click the Next button. At step 5. Add Data Source, click the Finish button.

## Viewing UserAssist with Registry Viewer

UserAssist 是用户活动的一种线索。保留用户、键路径、值和时间的原始含义，结合其他来源复核。

In the lower right pane of Autopsy, navigate to:

ROOT\Software\Microsoft\Windows\CurrentVersion\Explorer\UserAssist

In the lower right pane of Autopsy, click the + sign to expand the UserAssist key.

One or more subkeys with long names consisting of random letters and numbers appear. Expand one of the subkeys and click the Count subkey.

If you see "Number of values: 0", as outlined in red in the image below, try expanding another subkey.
