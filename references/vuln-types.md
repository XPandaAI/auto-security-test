# 漏洞类型参考

所有支持检测的漏洞类型及其 payload、判定特征、风险等级和修复建议。

## 基础漏洞

### SQL 注入

**检测 Payload**:
- `' OR '1'='1`
- `' OR '1'='1' --`
- `' OR '1'='1' /*`
- `admin' --`
- `1' ORDER BY 1--`
- `1' ORDER BY 10--`

**判定特征**: 响应中出现 SQL 错误信息（SQL syntax, mysql_fetch, ORA-01756 等）

**风险等级**: 高危

**修复建议**: 参数化查询、预编译语句、输入白名单验证、WAF

---

### XSS 跨站脚本

**检测 Payload**:
- `<script>alert('XSS')</script>`
- `<img src=x onerror=alert('XSS')>`
- `<svg onload=alert('XSS')>`
- `javascript:alert('XSS')`
- `'-alert('XSS')-'`

**判定特征**: payload 原样出现在响应中

**风险等级**: 中危

**修复建议**: 输出编码、CSP 策略、HttpOnly Cookie、输入验证

---

### 目录遍历

**检测 Payload**:
- `../../../etc/passwd`
- `..\..\..\windows\system.ini`
- `....//....//....//etc/passwd`
- `%2e%2e%2f%2e%2e%2f%2e%2e%2fetc%2fpasswd`

**判定特征**: 响应中出现 root:、daemon:、[extensions] 等系统文件内容

**风险等级**: 高危

**修复建议**: 路径白名单验证、过滤 .. 和 /、使用 chroot、最小权限

---

### 文件包含

**检测 Payload**:
- `/etc/passwd`
- `php://filter/convert.base64-encode/resource=index.php`
- `file:///etc/passwd`

**测试参数**: file, page, include, path, document

**风险等级**: 高危

**修复建议**: 白名单验证、禁用远程包含、open_basedir 限制

---

### 命令注入

**检测 Payload**:
- `| ls`、`; ls`、`& dir`
- `| cat /etc/passwd`、`; cat /etc/passwd`

**测试参数**: cmd, command, exec, ping, host

**判定特征**: 响应中出现 bin、root、windows、volume 等系统信息

**风险等级**: 高危

**修复建议**: 避免调用系统命令、输入严格验证、沙箱隔离

---

## 逻辑漏洞

### 价格篡改

**测试用例**: price=-1, price=0, price=0.01, price=999999999

**测试参数**: price, amount, total, cost, fee

**风险等级**: 高危

**修复建议**: 服务端价格验证、价格签名、支付网关二次确认

---

### 数量溢出

**测试用例**: quantity=0, quantity=-1, quantity=999999, quantity=abc

**风险等级**: 中危

**修复建议**: 服务端数量校验、类型检查、范围限制

---

### 水平越权

**测试方法**: 修改 user_id 参数尝试访问其他用户资源

**判定特征**: 状态码200 + 响应包含用户数据

**风险等级**: 高危

**修复建议**: 服务端权限校验、资源所有权验证、RBAC

---

### 垂直越权

**测试方法**: 直接访问 /admin、/administrator、/manage、/console

**判定特征**: 状态码200 + 响应包含管理界面特征词

**风险等级**: 高危

**修复建议**: 访问控制中间件、路由级权限验证、统一鉴权

---

### 优惠券滥用

**测试用例**: 常见测试码 TEST123、DISCOUNT50、FREE、100OFF

**风险等级**: 中危

**修复建议**: 优惠券唯一性校验、使用次数限制、服务端验证

---

### API 速率限制绕过

**测试方法**: 连续发送10个请求，检查是否全部成功

**风险等级**: 中危

**修复建议**: 实施速率限制、IP + 用户ID 双重限制、令牌桶算法

---

## 配置漏洞

### 默认凭据

**测试凭据**: admin/admin, admin/123456, admin/password, root/root, test/test

**测试接口**: POST /login

**风险等级**: 高危

**修复建议**: 强制修改默认密码、密码复杂度策略、登录失败锁定

---

### 信息泄露

**敏感文件**: robots.txt, sitemap.xml, .git/config, .env, config.php, web.config

**风险等级**: 中危

**修复建议**: 禁止目录列表、移除敏感文件、自定义错误页面

---

### 不安全配置

**检测项**: OPTIONS 方法是否启用

**风险等级**: 低危

**修复建议**: 禁用不必要的 HTTP 方法、安全响应头配置

---

## IP 安全测试

### 端口扫描

**常见端口**: 21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1433, 1521, 3306, 3389, 5432, 5900, 6379, 8080, 8443, 27017

**方法**: socket connect 超时检测

### SSL 证书检测

**检测项**: 证书是否存在、是否有效、是否与域名/IP 匹配

### 目录扫描

**常见路径**: /, /admin, /login, /wp-admin, /administrator, /manager, /console, /api, /test, /backup, /config, /phpmyadmin, /adminer, /server-status, /health, /metrics, /info 等21个
