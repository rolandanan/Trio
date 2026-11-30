# 验证官方发布文件

1. 从官方 Release 下载 IPA、同名 .sha256 校验文件及其 .sig 分离签名。
2. 从可信渠道取得并保存发布公钥。首次公钥可从本仓库的 [公钥文件](Trio-release-ed25519.pub.txt) 获取；公钥与安装包若仅来自同一个已被攻陷的渠道，仍不能独立建立信任。
3. 使用支持 Ed25519 的 OpenSSL 验证校验文件的来源签名，再核对 IPA 的 SHA-256。

```sh
openssl pkeyutl -verify -rawin -pubin -inkey Trio-release-ed25519.pub.txt -in Trio-v1.3.0.ipa.sha256 -sigfile Trio-v1.3.0.ipa.sha256.sig
shasum -a 256 -c Trio-v1.3.0.ipa.sha256
```

旧版本可能只有 SHA-256；不要将不存在的数字签名描述为已验证。v1.3.0 新增来源签名附件不改变原 IPA 内容。

SHA-256 检查完整性，独立数字签名增强来源可信度；它们不是 Apple 安装签名。请先验证原始下载包，再使用合法兼容的工具重新签名；重签名后文件哈希会变化。App 不以原始 Team ID、证书或完整文件哈希限制正常使用。
