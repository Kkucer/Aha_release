# 阿哈提醒

[打开网页版](https://zhoumourenrasp.tail3c5713.ts.net:10000/) · [下载 Mac 版](https://github.com/zMr2010/Aha_release/releases/tag/v2.3.0) · [所有版本](https://github.com/zMr2010/Aha_release/releases)

先看今天该做什么，临近截止再提醒。来自日历和群消息的同一场活动放在一起，保留出处。可以直接在 Mac 通知上点「知道了」或「10 分钟后提醒」。

## 日历和提醒

同一本课表里的两至四节连堂会合成一项，第一节前提醒一次。可查看每节时间，按第二节时间找到整堂课。换教室、不同班号和真正撞期的活动分开显示。

同一场活动从不同日历或群通知同步进来时，能核对的副本只显示一次。中英文标题都可搜索，已知的结束时间会保留。课程群里明确的自习通知与作业截止会标在相应课程下。日历只读，课表原件不变。

## 安装

适用于 macOS 12.3 及以上版本。在苹果菜单的「关于本机」查看芯片或处理器。打开对应的 DMG，把「阿哈提醒」拖到「应用程序」。也可以解压同一架构的 ZIP，两种格式选一种即可。

| 设备 | 安装镜像 | 压缩包 |
| --- | --- | --- |
| Apple 芯片 Mac | [下载 DMG](https://github.com/zMr2010/Aha_release/releases/download/v2.3.0/Aha-Reminders-2.3.0-macOS-Apple-Silicon.dmg) | [下载 ZIP](https://github.com/zMr2010/Aha_release/releases/download/v2.3.0/Aha-Reminders-2.3.0-macOS-Apple-Silicon.zip) |
| Intel Mac | [下载 DMG](https://github.com/zMr2010/Aha_release/releases/download/v2.3.0/Aha-Reminders-2.3.0-macOS-Intel.dmg) | [下载 ZIP](https://github.com/zMr2010/Aha_release/releases/download/v2.3.0/Aha-Reminders-2.3.0-macOS-Intel.zip) |

使用本机临时签名，未获 Apple 开发者签名与公证。macOS 可能阻止首次运行。请先确认下载来源，使用 `shasum -a 256 文件名` 和 [SHA256SUMS](https://github.com/zMr2010/Aha_release/releases/download/v2.3.0/SHA256SUMS) 核对，再按 [Apple 官方说明](https://support.apple.com/zh-cn/guide/mac-help/mh40616/mac)处理。无需关闭系统安全保护。

## 在手机和电脑上看同一份安排

1. 在负责提醒的 Mac 上打开「阿哈提醒」，点右上角 **多端同步**，用阿哈账号 **登录并同步**。已有的阿哈账号可沿用，注册新账号需要邀请码。只用本机提醒可跳过登录。
2. 在 Windows、另一台 Mac、iPhone 或安卓设备上[打开阿哈网页版](https://zhoumourenrasp.tail3c5713.ts.net:10000/)，登录同一账号。也可以用手机扫 Mac 上显示的二维码。二维码只含网址。
3. 常用设备可把网页添加到主屏幕或桌面。iPhone 在 Safari 的分享菜单里选择「添加到主屏幕」，安卓在 Chrome 菜单里安装，Windows 可用 Edge 或 Chrome 安装。公共设备请勿勾选「保持登录」。

网页版能查今天、日程和近期记录，也能添加提醒、确认、延后十分钟或完成任务。**一个账号只用一台 Mac 负责同步和系统通知**。关掉窗口可以继续运行。Mac 休眠、断网或退出时，其他设备可看最近的副本，已提交的操作等 Mac 再次上线后确认。网页没有独立的后台推送。时间均按北京时间显示。

## 飞书和隐私

- 需要读取飞书时，在 Mac 里点「连接飞书」。已有个人授权可沿用。初次使用按提示创建专用应用、登录飞书，再开启读取。组织可能要求管理员审批。已内置[飞书官方 CLI](https://github.com/larksuite/cli)，不要向他人索取或转交令牌、密钥和登录目录。
- 同步范围包括可见提醒、过去 60 天至未来 120 天的日程及近期完成、收悉、笔记和梦境摘要。标题可能包含通知内容。同步使用 HTTPS，摘要和待处理操作加密保存。聊天存档、飞书授权与模型密钥留在原电脑。
- 手机和其他电脑只需登录阿哈。网页退出会清掉这台设备的登录和离线副本。在原 Mac 的「多端同步」中选择「停用并清除云端副本」，可清除云端数据并让其他设备在下次联网时退出，本机记录保留。

---

这个仓库用于分发成品。「阿哈提醒」2.3.0 构建 19 为独立版，Windows、安卓和 iPhone 使用相同的可安装网页。找旧版「阿哈」安装程序请到 [2.0.8](https://github.com/zMr2010/Aha_release/releases/tag/v2.0.8)。
