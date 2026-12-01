<p align="center"><img src="assets/trio-icon.png" width="96" alt="Trio"></p>
<h1 align="center">Trio</h1>
<p align="center"><strong>账单 · 订阅 · 物品</strong></p>
<p align="center">让每一笔支出、每一项订阅、每一件物品，都有清晰的记录。</p>

一款本地优先的 iOS 个人财务与物品管理 App，将日常记账、订阅管理和物品管理整合在一个应用中。

<p align="center">
<a href="https://github.com/rolandanan/Trio/releases/latest"><img src="https://img.shields.io/github/v/release/rolandanan/Trio?label=Version" alt="最新正式版本"></a>
<img src="https://img.shields.io/badge/iOS-18%2B-606060" alt="iOS 18 及以上">
<img src="https://img.shields.io/badge/本地优先-设计-606060" alt="本地优先">
<img src="https://img.shields.io/badge/闭源软件-官方发布-606060" alt="闭源软件官方发布">
</p>

## 下载 Trio

<!-- preview-release:start v1.3.1 -->
**最新公开预发布：[Trio v1.3.1](https://github.com/rolandanan/Trio/releases/tag/v1.3.1)**

**[下载 v1.3.1 IPA](https://github.com/rolandanan/Trio/releases/download/v1.3.1/Trio-v1.3.1.ipa)**

36 项选定自动化测试已通过；真机升级、正常重签名、部分系统功能与真机性能仍待验收。此版本为 Pre-release，正式 Latest 保留为下方版本。升级前先导出完整 JSON 备份，不要先卸载。
<!-- preview-release:end -->

<!-- release-current:start -->
当前公开正式版本：**Trio v1.3.0**

**[下载最新 IPA](https://github.com/rolandanan/Trio/releases/download/v1.3.0/Trio-v1.3.0.ipa)**
<!-- release-current:end -->

[安装指南](docs/INSTALLATION.md) · [更新日志](CHANGELOG.md) · [历史版本](https://github.com/rolandanan/Trio/releases)

### 30 秒安装避坑提示

1. 进入 Release 下载 `.ipa` 安装包，**不要下载页面底部的 Source code (zip / tar.gz)**；后者是发布仓库资料，不是 iOS 安装包。
2. 这是未签名 IPA，需自行使用合法兼容的签名方式，例如 AltStore、SideStore、Sideloadly 或个人证书。不同工具与系统的支持范围不同；TrollStore 不作为本应用已验证的兼容安装方案。
3. 包内包含 Widget 扩展。免费 Apple 个人团队签名通常需 7 天续签，并受 App ID / 已安装应用额度约束；扩展和 App Group 必须正确处理，不能只签主 App。具体额度以 [Apple 个人团队说明](https://developer.apple.com/help/account/basics/about-your-developer-account)与工具当前说明为准。
4. **覆盖升级前先导出完整 JSON 备份，不要先卸载旧 App。** 真机升级、正常重签名及部分系统交互仍待完整验收，详见安装指南。

## 三种记录，一个地方

### 账单与预算

记录收入和支出，管理分类与预算，通过账单日历、趋势与分类报表掌握资金流动；快捷记账减少重复操作。

### 订阅与续费

集中管理周期费用、续费日期、提醒和实际付款记录，在续费日历中安排接下来的支出。

### 物品与持有成本

保存物品照片、购买时间和价格，查看持有时长与日均成本，管理库存、维修及出售记录。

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
5ff95791ed2b62bf31071d31bb2a20b88d86e93f5f984d9c4c6c65d8270ef616
```

```text
-----BEGIN PUBLIC KEY-----
MCowBQYDK2VwAyEA/h0lrhywU5W3yJjvqRs6oFFrFDU4fCblRCXW8S4+WIc=
-----END PUBLIC KEY-----
```

首次取得公钥后应通过可信渠道核对并独立保存；README、Release 和公钥若都来自同一受侵账户，不能构成完全独立的信任。请在重签名前验证清单签名和 IPA 哈希。详见[跨平台验签指南](docs/VERIFY_RELEASE.md)。

## 用户反馈与版权

[报告问题](https://github.com/rolandanan/Trio/issues/new?template=bug_report.md) · [功能建议](https://github.com/rolandanan/Trio/issues/new?template=feature_request.md) · [私密报告安全漏洞](https://github.com/rolandanan/Trio/security/advisories/new)

请使用虚构或脱敏内容，不要上传真实账单、数据库、账号密码、Apple ID 或设备授权信息。

Trio 是闭源 iOS 软件，本仓库用于产品介绍、官方版本发布及反馈。软件代码、原创设计和相关素材受适用法律保护；未经授权不得冒名发布、商业销售或擅自修改后重新分发。合法个人使用、兼容重签名、法定研究及第三方许可权利不受排除。

[软件许可](SOFTWARE_LICENSE.md) · [版权说明](COPYRIGHT.md) · [第三方声明](THIRD_PARTY_NOTICES.md) · [LICENSE](LICENSE)
