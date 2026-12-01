# 跨平台验证官方发布文件

从[最新正式 Release](https://github.com/rolandanan/Trio/releases/latest)下载四个文件：版本对应的 IPA、同名 `.ipa.sha256`、`.ipa.sha256.sig` 和 `Trio-release-ed25519.pub.txt`。例子中的 `$ipa` 应为实际下载的唯一正式 IPA 文件名。

## 首次固定公钥

长期固定副本：[仓库公钥](Trio-release-ed25519.pub.txt)。指纹计算方式为 **PEM 文件原始字节 SHA-256**，包含 LF 换行和末尾换行，不是 DER 或 OpenSSH 指纹；不要在编辑器中转换换行再比较。

```text
5ff95791ed2b62bf31071d31bb2a20b88d86e93f5f984d9c4c6c65d8270ef616
```

首次指纹应通过事先可信的渠道核对，并独立保存公钥。仅从同一个 Release 同时取得公钥和签名，不能证明该渠道本身没有被攻陷。README 和 SECURITY 固定值增加可审计性，但同一账号整体失陷时仍需独立信任来源。

## macOS

需要支持 Ed25519 和 `pkeyutl -rawin` 的 OpenSSL 3 或更新兼容版本；系统预装的 LibreSSL 不一定支持。以下命令在四个下载文件所在目录执行：

```sh
shasum -a 256 Trio-release-ed25519.pub.txt
ipa=$(find . -maxdepth 1 -name 'Trio-v*.ipa' -print)
[ -n "$ipa" ] && [ "$(printf '%s\n' "$ipa" | wc -l | tr -d ' ')" = 1 ] || exit 1
openssl pkeyutl -verify -rawin -pubin -inkey Trio-release-ed25519.pub.txt -in "$ipa.sha256" -sigfile "$ipa.sha256.sig"
shasum -a 256 -c "$ipa.sha256"
```

先人工核对公钥指纹；只有签名与 IPA 校验均成功才继续安装。

## Linux

使用同样的兼容 OpenSSL 和签名命令；公钥指纹和 IPA 完整性分别使用：

```sh
sha256sum Trio-release-ed25519.pub.txt
set -- Trio-v*.ipa
[ "$#" -eq 1 ] && [ -f "$1" ] || exit 1
ipa="$1"
openssl pkeyutl -verify -rawin -pubin -inkey Trio-release-ed25519.pub.txt -in "$ipa.sha256" -sigfile "$ipa.sha256.sig"
sha256sum -c "$ipa.sha256"
```

## Windows PowerShell

先安装支持 Ed25519 的可信 OpenSSL，并确保 `openssl` 可用。以下脚本会拒绝公钥不匹配、多个 IPA、验签失败及 IPA 哈希不匹配：

```powershell
$pin = '5ff95791ed2b62bf31071d31bb2a20b88d86e93f5f984d9c4c6c65d8270ef616'
if ((Get-FileHash .\Trio-release-ed25519.pub.txt -Algorithm SHA256).Hash.ToLowerInvariant() -ne $pin) { throw 'Public key mismatch' }
$files = @(Get-ChildItem -File | Where-Object { $_.Name -match '^Trio-v[0-9]+\.[0-9]+\.[0-9]+\.ipa$' })
if ($files.Count -ne 1) { throw 'Expected exactly one official IPA' }
$ipa = $files[0].Name
openssl pkeyutl -verify -rawin -pubin -inkey Trio-release-ed25519.pub.txt -in "$ipa.sha256" -sigfile "$ipa.sha256.sig"
if ($LASTEXITCODE -ne 0) { throw 'Signature verification failed' }
$line = (Get-Content -Raw "$ipa.sha256").Trim()
if ($line -notmatch '^([0-9a-fA-F]{64})\s+\*?(.+)$') { throw 'Invalid checksum file' }
$expected = $Matches[1]; $listed = $Matches[2]
if ($listed -ne $ipa) { throw 'Unexpected checksum filename' }
if ((Get-FileHash $ipa -Algorithm SHA256).Hash -ne $expected) { throw 'IPA hash mismatch' }
```

Windows/Linux 指令已按对应工具语法整理；维护者本机实测平台与其他平台未实测状态会在验收记录中区分。

## 校验边界

SHA-256 检查完整性；Ed25519 分离签名增强清单来源可信度；Apple 应用签名负责系统安装和运行。先验证下载原包，再合法重签名，重签名后哈希会改变。App 不强制绑定原 Team、证书或原 IPA 哈希。

旧版未提供来源签名时，只能进行其实际提供的校验；撤销与轮换规则见 [SECURITY](../SECURITY.md)。
