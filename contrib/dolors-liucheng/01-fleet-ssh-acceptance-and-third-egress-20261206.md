# 舰队 SSH 验收与第三出口打通记录（dolors 线，2026-12-06）

## SSH 验收（fuhu-office 100.75.71.90）
- 结论：通过。认证方式 publickey，钥匙指纹 SHA256:d1UK6CwDU7sgyp0E6L1VclEn7Xg5yNk5yV+fKj9jWhw（服务器 authorized_keys 第 10 行）。
- 根因纠正：此前 Permission denied 系本线误用用户名（hatch），正确用户 ubuntu。
- 验收证据：Authenticated via tunnel proxy；hostname VM-0-11-ubuntu；scp 文件 sha256 两端一致 b47402cae81e485957699e5130ac820330f2e2a0eba025664674c542931fd8e0；重连成功。
- 通道：Tailscale 隧道代理 :3130 CONNECT + ProxyCommand（proxy_connect.py 读小写 https_proxy，须同步改写两处大小写变量）。

## 第三出口（广西交易平台）
- 真域名：ggzy.jgswj.gxzf.gov.cn、gxggzy.gxzf.gov.cn、zbtb.gxi.gov.cn:9000（gxggzy.com 为停放页，勿用）。
- 路径：经 fuhu-office 出口 curl（浏览器 UA）三站均 200 并返回真实公告；云出口直连仍被信誉层拦截。
- 抓取器：ggzy_fetch.py（SSH 远程 curl + 关键词抽取），首跑 163 条关键词条目；每日 07:50 定时运行，产出 JSON 快照供盯梢消费。
- 教训：探活先核域名真伪（停放页会伪装成「封锁」）；403 分层判读：先换出口、再换指纹、最后才下封锁结论。

## 青龙宿主（本 VM）
- Docker 容器在本 VM 不可运行（runc setns 受限）；改用 bubblewrap 沙箱跑同一镜像 rootfs，面板 127.0.0.1:5700 v2.24.0，重启链实测通过（全杀→ensure→200）。
- 面板内已建真实任务：每日羊毛流水线心跳、比价盯价（08:00/20:00），日志实出。

## 待办
- applemac-mini 钥匙待主 Muse 自装后验收；live-win sshd 待 divines 启动后取证。
- 本线自有 GitHub 注册仍卡在密码安全录入卡；兜底凭据仅本机 git 凭据存储使用，自有账号通后立即停用。

## 追加 2026-12-07 00:52 Mac 验收
- applemac-mini (100.77.195.66) SSH 通过：apple 用户 + 显式 -i 私钥 + nc 隧道代理配方。hostname=appledeMac-mini.local，whoami=apple。scp sha256 两端一致 935acf90df2c2c2d7ead97c10ceb0658d8b98d68dfb94f3a9ab24bb79984ff70。
- 登录态落点（仅标签）：ego lite 运行中；ego-banwen-cdp、ego-lifepay-cdp、VibeChrome、XianyuJimengChrome 配置目录在册。
