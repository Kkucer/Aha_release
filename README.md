# 阿哈提醒 3.0.0

[打开网页版](https://aha.517group.cn/) · [下载 Mac 版](https://github.com/zMr2010/Aha_release/releases/tag/v3.0.0)

阿哈提醒是独立的日程和待办应用。打开「今天」看下一件事，临近开始或截止时收到提醒。

- **今天**会显示接下来该做的事。直接在 Mac 通知上点「知道了」或「10 分钟后提醒」。
- **日程**会把多个日历和群通知里的同一场活动放在一起，保留来源。两到四节连堂只在第一节前提醒，展开后可查看每节课和课间。课程的自习通知和作业截止会标在课表上。
- **记录**支持搜索已完成的事项和原始通知。开启 AI 汇总后，可以继续追问并查阅出处。
- **多端同步**支持用同一账号在 Mac、Windows、iPhone 和安卓上查看安排。可以在手机上新增提醒，在电脑上完成。

**开放注册**　现在每个人都可以直接在[网页版](https://aha.517group.cn/)或 Mac 版注册。已有账号、设备绑定和日程继续保留。

## 安装与更新

适用于 macOS 12.3 及以上版本。在苹果菜单的「关于本机」查看芯片或处理器。打开对应的 DMG，把「阿哈提醒」拖到「应用程序」。也可以解压同一架构的 ZIP，两种格式选一种即可。

| 设备 | 安装镜像 | 压缩包 |
| --- | --- | --- |
| Apple 芯片 Mac | [下载 DMG](https://github.com/zMr2010/Aha_release/releases/download/v3.0.0/Aha-Reminders-3.0.0-macOS-Apple-Silicon.dmg) | [下载 ZIP](https://github.com/zMr2010/Aha_release/releases/download/v3.0.0/Aha-Reminders-3.0.0-macOS-Apple-Silicon.zip) |
| Intel Mac | [下载 DMG](https://github.com/zMr2010/Aha_release/releases/download/v3.0.0/Aha-Reminders-3.0.0-macOS-Intel.dmg) | [下载 ZIP](https://github.com/zMr2010/Aha_release/releases/download/v3.0.0/Aha-Reminders-3.0.0-macOS-Intel.zip) |

在 Mac 上更新时，先按 ⌘Q 退出阿哈提醒，再替换原应用。已有的提醒、日程和飞书授权会保留。可在「阿哈提醒 → 关于阿哈提醒」确认版本为 3.0.0（构建 22）。

使用本机临时签名，未获 Apple 开发者签名与公证。macOS 可能阻止首次运行。请先确认下载来源，使用 `shasum -a 256 文件名` 和 [SHA256SUMS](https://github.com/zMr2010/Aha_release/releases/download/v3.0.0/SHA256SUMS) 核对，再按 [Apple 官方说明](https://support.apple.com/zh-cn/guide/mac-help/mh40616/mac)处理。无需关闭系统安全保护。

## 在手机和电脑上看同一份安排

1. 打开[网页版](https://aha.517group.cn/)，点 **注册账号**，填写用户名和至少 8 个字符的密码，点 **注册并登录**。已有账号直接登录。
2. 在负责提醒的 Mac 上打开「阿哈提醒」，点右上角 **多端同步**，用同一账号 **登录并同步**。也可以直接在未绑定的 Mac 上选 **注册**，填写用户名和密码后点 **注册并同步**。只用本机提醒可跳过登录。
3. 在 Windows、另一台 Mac、iPhone 或安卓设备上[打开阿哈网页版](https://aha.517group.cn/)，用同一账号登录。首次打开新网址时需要重新登录。也可以用手机扫 Mac 上显示的二维码。二维码只含网址。
4. 在「账号与同步」里可以确认网页版为 3.0.0。常用设备可把网页添加到主屏幕或桌面。iPhone 在 Safari 的分享菜单里选择「添加到主屏幕」，安卓在 Chrome 菜单里安装，Windows 可用 Edge 或 Chrome 安装。公共设备请勿勾选「保持登录」。

网页版能查今天、日程和近期记录，也能添加提醒、确认、延后十分钟或完成任务。**一个账号只用一台 Mac 负责同步和系统通知**。关掉窗口可以继续运行。Mac 休眠、断网或退出时，其他设备可看最近的副本，已提交的操作等 Mac 再次上线后确认。网页没有独立的后台推送。时间均按北京时间显示。

## 飞书和隐私

- 需要读取飞书时，在 Mac 里点「连接飞书」。已有个人授权可沿用。初次使用按提示创建专用应用、登录飞书，再开启读取。组织可能要求管理员审批。已内置[飞书官方 CLI](https://github.com/larksuite/cli)，不要向他人索取或转交令牌、密钥和登录目录。
- 同步范围包括可见提醒、过去 60 天至未来 120 天的日程及近期完成、收悉、笔记和梦境摘要。标题可能包含通知内容。同步使用 HTTPS，摘要和待处理操作加密保存。聊天存档、飞书授权与模型密钥留在原电脑。
- 手机和其他电脑只需登录阿哈。网页退出会清掉这台设备的登录和离线副本。在原 Mac 的「多端同步」中选择「停用并清除云端副本」，可清除云端数据并让其他设备在下次联网时退出，本机记录保留。
