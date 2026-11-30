# 安全提示

发现漏洞请使用本仓库 Security 页面的私有漏洞报告入口，避免在公开 Issue 中披露敏感细节。

仓库会检查完整 Git 历史中的密钥、签名材料、数据库和误入的 App 源码；公开 IPA 放在 Release 资产中，上传前移除设备授权材料。Actions 只允许 GitHub 官方 Action 并要求完整 SHA 固定，默认令牌只读。

Trio 官方不会要求用户提供 Apple ID 密码、双重验证码、私钥、`.p12` 文件或个人签名证书。请勿在公开 Issue 中上传这些内容，也不要上传设备 UDID、真实账单、数据库备份或包含个人信息的日志。

第三方签名工具和重签名服务不属于 Trio 官方服务；第三方重新打包的 IPA 不属于官方版本。只有本仓库 [Releases](https://github.com/rolandanan/Trio/releases) 发布的文件属于官方 Trio Release。
