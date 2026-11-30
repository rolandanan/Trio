<p align="center">
  <img src="assets/trio-icon.png" alt="Trio App 图标" width="100">
</p>

<h1 align="center">Trio</h1>

<p align="center">
  <strong>Money · Subscriptions · Things</strong><br>
  三种价值，一个地方管理。<br>
  一款本地优先的 iOS 账单、订阅与物品管理 App。
</p>

<p align="center">
  <img src="https://img.shields.io/badge/iOS-18%2B-5067A7" alt="支持 iOS 18 及以上版本">
  <a href="https://github.com/rolandanan/Trio/releases/latest"><img src="https://img.shields.io/github/v/release/rolandanan/Trio?label=Latest%20Version" alt="最新版本"></a>
  <a href="https://github.com/rolandanan/Trio/releases/latest"><img src="https://img.shields.io/badge/IPA-Download-36A772" alt="下载 IPA"></a>
</p>

<p align="center">
  <a href="https://github.com/rolandanan/Trio/releases/latest">下载最新版本</a> ·
  <a href="#一个-app管理三种价值">功能介绍</a> ·
  <a href="docs/INSTALLATION.md">安装说明</a> ·
  <a href="CHANGELOG.md">更新日志</a>
</p>

## 一个 App，管理三种价值

### 💰 Money

记录收入与支出，按周、月、年查看账单，管理分类与预算。

### 💳 Subscriptions

集中查看周期费用、续费日期和月度订阅支出。

### 📦 Things

记录物品的购买价格、当前价值、库存和位置，并与账单关联。

### 产品截图

以下画面来自 iPhone 17e 和 iPhone Air 模拟器；业务页面均使用虚构演示数据。

<p align="center">
  <img src="screenshots/01-home.png" alt="Trio 首页：账单、预算、物品与订阅概览" width="260">
  <img src="screenshots/02-money.png" alt="Trio 账单：收支、分类与当天明细" width="260">
  <img src="screenshots/03-subscriptions.png" alt="Trio 订阅：月度支出与续费列表" width="260">
</p>

<p align="center">
  <img src="screenshots/04-things.png" alt="Trio 物品：资产、库存与筛选" width="260">
  <img src="screenshots/05-dark-mode.png" alt="Trio 深色模式下的物品页面" width="260">
  <img src="screenshots/06-about.png" alt="Trio 关于页面：动态版本号与 GitHub 链接" width="260">
</p>

## 为什么是 Trio

记账告诉你钱花到哪里。Trio 还帮助你看清：

- **Money**：钱是怎么流动的。
- **Subscriptions**：哪些支出会持续发生。
- **Things**：花出去的钱最终变成了什么。

**Money · Subscriptions · Things**，三种价值，一个地方管理。

## 功能

| 模块 | 功能 |
| --- | --- |
| 💰 账单 | 收入、支出、分类、周／月／年周期与报表 |
| 🎯 预算 | 月预算、本月已用与剩余额度 |
| 💳 订阅 | 周期费用、续费日期与月度订阅支出 |
| 📦 物品 | 购买价格、当前价值、分类与状态 |
| 📍 位置 | 自定义放置位置 |
| 📊 库存 | 数量、单位、最低库存与出入库流水 |
| 🔗 关联 | Money 账单与 Things 物品关联 |
| 🏠 首页动态 | 点击近期动态，直接打开对应账单、订阅或物品记录 |
| 🌙 外观 | 浅色与深色模式 |
| ℹ️ 关于 | 动态版本号、App 介绍与 GitHub 链接 |

## 下载

当前公开版本：**Trio v1.3.0（Build 8）**

### [⬇️ 下载 Trio v1.3.0 IPA](https://github.com/rolandanan/Trio/releases/download/v1.3.0/Trio-v1.3.0.ipa)

当前公开 IPA 未签名，需要使用合法可用的签名方式安装。详见[安装说明](docs/INSTALLATION.md)。

### V1.3.0 · Build 8

[查看最新公开版本与校验文件](https://github.com/rolandanan/Trio/releases/latest)

“记录 / 报表”已移到日历上方并占满整行；新增订阅实际付款去重、物品出售维护与成本、首页自定义、备份恢复改进、小组件和快捷指令。

包含 Build 7 已通过 42 项选定单元与原生 UI 测试的应用修改，以及后续仓库安全修复；Build 8 从最新源码重新构建。真实 iPhone 升级、Face ID/相机/通知、全部桌面与锁屏小组件及快捷指令系统流程尚待完整验收。

公开 IPA 已移除签名和设备授权文件，须自行合法签名；包含 Widget 扩展，所用签名方式需要正确处理扩展与 App Group。安装前请先导出完整 JSON 备份并保留原安装包，不要先卸载旧 App。本版本已更新为本仓库的 Latest；[历史版本](https://github.com/rolandanan/Trio/releases)继续保留。

## 安装

下载后请先阅读[安装说明](docs/INSTALLATION.md)，确认签名方式及设备要求；未签名 IPA 不能直接点击安装。

## 隐私

Trio 是本地优先的 App。账单、订阅、物品和库存等用户数据保存在用户设备上。公开 GitHub 仓库不要求上传个人数据库，也不会要求提供 Apple ID 密码、证书私钥或签名文件。

提交 Issue 时，请勿上传真实账单、数据库备份、Apple ID、证书、设备 UDID 或其他个人信息。详见[隐私说明](PRIVACY.md)与[安全提示](SECURITY.md)。

## Official Releases

只有本仓库的 [GitHub Releases](https://github.com/rolandanan/Trio/releases) 发布的文件属于 Trio 官方版本。第三方 Fork、重新打包、重新签名或修改版均不属于官方 Trio Release。

## 版权

© 2026 Trio。详见 [LICENSE](LICENSE)。
