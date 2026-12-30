<p align="center"><img src="assets/trio-icon.png" width="96" alt="Trio"></p>
<h1 align="center">Trio</h1>
<p align="center"><strong>账单 · 订阅 · 物品</strong></p>
<p align="center">让每一笔支出、每一项订阅、每一件物品，都有清晰的记录。</p>

这个月还剩多少预算？下周有哪些订阅要扣款？买来的相机平均每天花了多少钱？Trio 把这些信息放进同一个 iPhone 首页，记录默认保存在本机。

[功能图览](#功能图览) · [AI 记账预览](#ai-记账预览) · [使用指南](docs/USER_GUIDE.md) · [下载与安装](docs/INSTALLATION.md)

<p align="center">
<a href="https://github.com/rolandanan/Trio/releases/latest"><img src="https://img.shields.io/github/v/release/rolandanan/Trio?label=Version" alt="最新正式版本"></a>
<img src="https://img.shields.io/badge/iOS-17%2B-606060" alt="iOS 17 及以上">
<img src="https://img.shields.io/badge/本地优先-设计-606060" alt="本地优先">
<img src="https://img.shields.io/badge/闭源软件-官方发布-606060" alt="闭源软件官方发布">
</p>

## 下载 Trio


<!-- release-current:start -->
当前公开正式版本：**Trio v1.3.6**

**[下载最新 IPA](https://github.com/rolandanan/Trio/releases/download/v1.3.6/Trio-v1.3.6.ipa)**
<!-- release-current:end -->

[安装指南](docs/INSTALLATION.md) · [更新日志](CHANGELOG.md) · [历史版本](https://github.com/rolandanan/Trio/releases)

### 30 秒安装避坑提示

1. 进入 Release 下载 `.ipa` 安装包，**不要下载页面底部的 Source code (zip / tar.gz)**；后者是发布仓库资料，不是 iOS 安装包。
2. 这是未签名 IPA，需自行使用合法兼容的签名方式，例如 AltStore、SideStore、Sideloadly 或个人证书。不同工具与系统的支持范围不同；TrollStore 不作为本应用已验证的兼容安装方案。
3. 包内包含 Widget 扩展。免费 Apple 个人团队签名通常需 7 天续签，并受 App ID / 已安装应用额度约束；扩展和 App Group 必须正确处理，不能只签主 App。具体额度以 [Apple 个人团队说明](https://developer.apple.com/help/account/basics/about-your-developer-account)与工具当前说明为准。
4. **覆盖升级前先导出完整 JSON 备份，不要先卸载旧 App。** 真机升级、正常重签名及部分系统交互仍待完整验收，详见安装指南。

## AI 记账预览

> **v1.4.1 体验预告** · 以下新功能尚未包含在上方正式版中，语音输入仍在进行设备兼容性验证。

在首页点 **AI 记账**，打字或按住说话。例如「昨天晚上八点微信打车 23.50 元」，Trio 会先生成一笔草稿。

| 时间 | 收支 | 分类 | 金额 | 支付方式 |
| --- | --- | --- | ---: | --- |
| 昨天 20:00 | 支出 | 交通 | ¥23.50 | 微信 |

核对后再保存。识别有误可以直接修改，按住说话时上滑可取消。文字由本地规则解析，分类不明时，可用的 Apple 端侧模型会尝试补充分类。语音需要设备支持离线中文识别。

新版还增加了**深色桌面图标**、按本月或今年**分享 CSV 账单**、可复制的小红书联系方式，以及供局域网客户端读取本月收支汇总的**只读 MCP**。[了解使用条件与隐私设置](docs/USER_GUIDE.md#新版功能预览)

## 功能图览

<p align="center"><a href="assets/features/overview.jpg"><img src="assets/features/overview.jpg" width="480" alt="Trio 总览：账单、订阅、物品与个人设置"></a></p>

| 首页 · 本月收支 | 账单 · 分类与预算 | 订阅 · 续费日历 |
| :---: | :---: | :---: |
| [![首页财务总览](assets/features/home.jpg)](assets/features/home.jpg) | [![账单周视图与分类卡片](assets/features/bills.jpg)](assets/features/bills.jpg) | [![订阅费用和到期提醒](assets/features/subscriptions.jpg)](assets/features/subscriptions.jpg) |
| 查看本月收入、支出和结余，跟踪预算使用进度。 | 按日期查流水，切换分类报表，管理门店储值卡。 | 查看近期续费日期和预计支出，提前设置提醒。 |

| 物品 · 日均成本 | 我的 · 快捷操作与隐私 |
| :---: | :---: |
| <a href="assets/features/things.jpg"><img src="assets/features/things.jpg" width="310" alt="相机的购买价格、持有天数与日均成本"></a> | <a href="assets/features/settings.jpg"><img src="assets/features/settings.jpg" width="310" alt="自动记账、小组件与金额隐私设置"></a> |
| 记录购买、维修和出售。以 600 元的相机为例，使用 335 天，单算购入价约为 1.79 元／天。 | 设置基准货币、分类和主题，配置快捷指令及小组件金额隐私。 |

以上为 AI 生成的功能示意图，点击可放大。图中文字、金额及布局以应用实际显示为准。

## 实际界面

以下均为真实 App 模拟器截图：首页展示空数据环境，其余使用历史虚构演示数据，界面细节可能与当前版本不同。

<p><img src="screenshots/07-home-v131.png" width="260" alt="Trio 首页空数据演示"> <img src="screenshots/02-money.png" width="260" alt="账单记录"> <img src="screenshots/03-subscriptions.png" width="260" alt="订阅管理"></p>
<p><img src="screenshots/04-things.png" width="260" alt="物品管理"> <img src="screenshots/05-dark-mode.png" width="260" alt="深色模式"></p>

## 按自己的方式使用

自定义首页，切换深色模式，使用完整文件备份或 WebDAV。小组件与快捷指令已实现，完整系统交互仍在验收；可用性取决于设备、系统和签名授权。

## 数据隐私

Trio 采用本地优先的数据管理设计。主动使用 WebDAV、局域网换机或系统分享时，数据会传往你选择的位置。小组件通过 App Group 共享必要快照。

[隐私说明](PRIVACY.md) · [安全说明](SECURITY.md) · [使用指南](docs/USER_GUIDE.md)

## 官方来源验证

固定发布公钥：[Trio-release-ed25519.pub.txt](docs/Trio-release-ed25519.pub.txt)。以下指纹采用 **PEM 文件原始字节（UTF-8、LF 换行及末尾换行）SHA-256**，不是 DER 或 SSH 指纹：

```text
e6ef6c59bc85401c19cf2a44f950913e5972753e829568796cf0885a5d39078d
```

```text
-----BEGIN PUBLIC KEY-----
MCowBQYDK2VwAyEAczY+nrMUs8HR3MOiXSDDiQ3ZKPMU8/diWEvPxUqEMQM=
-----END PUBLIC KEY-----
```

首次取得公钥后应通过可信渠道核对并独立保存；README、Release 和公钥若都来自同一受侵账户，不能构成完全独立的信任。请在重签名前验证清单签名和 IPA 哈希。详见[跨平台验签指南](docs/VERIFY_RELEASE.md)。

## 用户反馈与版权

小红书搜索用户 **Rolanddaan**，可私信反馈使用体验。公开问题请附上系统版本、Trio 版本和复现步骤。

[报告问题](https://github.com/rolandanan/Trio/issues/new?template=bug_report.md) · [功能建议](https://github.com/rolandanan/Trio/issues/new?template=feature_request.md) · [私密报告安全漏洞](https://github.com/rolandanan/Trio/security/advisories/new)

请使用虚构或脱敏内容，不要上传真实账单、数据库、账号密码、Apple ID 或设备授权信息。

Trio 是闭源 iOS 软件，本仓库用于产品介绍、官方版本发布及反馈。软件代码、原创设计和相关素材受适用法律保护；未经授权不得冒名发布、商业销售或擅自修改后重新分发。合法个人使用、兼容重签名、法定研究及第三方许可权利不受排除。

[软件许可](SOFTWARE_LICENSE.md) · [版权说明](COPYRIGHT.md) · [第三方声明](THIRD_PARTY_NOTICES.md) · [LICENSE](LICENSE)
