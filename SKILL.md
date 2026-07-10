---
name: auto-security-test
description: 自动化安全测试系统，对网址、IP地址进行漏洞扫描与安全评估，生成多格式报告并可选上传至WPS云文档。支持基础漏洞（SQL注入、XSS、目录遍历）、逻辑漏洞（越权、价格篡改、API限速绕过）、配置漏洞（信息泄露、默认凭据）检测，以及IP端口扫描和SSL证书检测。适用于用户要求安全测试、漏洞扫描、渗透测试、网站安全检测、IP安全检查等场景。触发关键词：安全测试、漏洞扫描、渗透测试、网站安全、端口扫描、SQL注入检测、XSS检测。
---

# 自动化安全测试系统

对目标网址或IP地址执行安全测试，生成结构化报告（JSON + Markdown），可选上传至WPS云文档。

## 合规前提

- **仅测试已获明确授权的目标**
- 遵守《网络安全法》等法律法规
- 测试前须确认目标的所有权和授权范围

## 使用流程

### 1. 基础漏洞扫描（网址）

```python
import sys, os
sys.path.insert(0, r"<SKILL_DIR>/scripts")
from basic_vulnerability_scanner import BasicVulnerabilityScanner

scanner = BasicVulnerabilityScanner("https://target.com")
scanner.check_sql_injection("https://target.com/search")
scanner.check_xss("https://target.com/search")
scanner.check_directory_traversal("https://target.com/download")
report = scanner.generate_report()
```

### 2. 逻辑漏洞扫描（网址）

```python
from logic_vulnerability_scanner import LogicVulnerabilityScanner

scanner = LogicVulnerabilityScanner("https://target.com")
scanner.check_price_manipulation("https://target.com/order")
scanner.check_quantity_overflow("https://target.com/cart")
scanner.check_horizontal_privilege_escalation("https://target.com/profile")
scanner.check_vertical_privilege_escalation("https://target.com/admin")
scanner.check_coupon_abuse("https://target.com/checkout")
scanner.check_api_rate_limit_bypass("https://target.com/api/v1/data")
report = scanner.generate_report()
```

### 3. IP地址安全测试

```python
from ip_security_tester import IP地址安全测试器

tester = IP地址安全测试器("47.99.112.7", 443)
results = tester.run_full_test()
# 返回 dict：目标IP、端口、测试时间、测试项目、发现项、风险等级
```

IP测试包含：端口扫描（24个常见端口）、SSL证书检测、HTTP/HTTPS服务识别、目录扫描（21个常见路径）、10种漏洞快速测试。

### 4. 通用漏洞检测模板

支持 SQL注入、XSS、文件包含、命令注入、权限提升、信息泄露 6类漏洞的深度检测，输出 JSON 报告。

```python
from vuln_detector import VulnDetector

detector = VulnDetector("https://target.com", "基础漏洞")
results = detector.run_full_scan()
```

详见 `references/vuln-types.md` 了解每种漏洞的检测 payload 和判定逻辑。

### 5. 报告生成

```python
from report_generator import 通用报告生成器

gen = 通用报告生成器("https://target.com", "安全测试", test_results)
files = gen.batch_generate("/output/dir", ["JSON", "MARKDOWN", "HTML"])
```

### 6. 一键全流程

```python
from automated_security_tester import AutomatedSecurityTester

tester = AutomatedSecurityTester("https://target.com", "url")
tester.run_full_scan(upload_cloud=False)  # 设为 True 上传云文档
report_path = tester.save_report()
```

## 脚本清单

| 脚本 | 说明 |
|------|------|
| `basic_vulnerability_scanner.py` | SQL注入/XSS/目录遍历检测 |
| `logic_vulnerability_scanner.py` | 价格篡改/越权/优惠券/API限速检测 |
| `ip_security_tester.py` | IP端口扫描+SSL+目录+漏洞 |
| `vuln_detector.py` | 通用漏洞检测模板（6类漏洞） |
| `vuln_exploit.py` | 通用漏洞利用模板（验证与演示） |
| `vuln_repair.py` | 通用漏洞修复指导模板 |
| `report_generator.py` | JSON/Markdown/HTML 多格式报告 |
| `automated_security_tester.py` | 主控制器，整合扫描+报告 |
| `cloud_uploader.py` | WPS云文档上传（三步上传流程） |

## 参考资料说明

- **`references/vuln-types.md`**：全部漏洞类型的 payload 列表、判定特征、风险等级、修复建议
- **`references/report-templates.md`**：报告格式规范（JSON/Markdown/HTML 结构定义）
- **`assets/report-template.md`**：报告模板文件

## 云文档上传

使用 WPS Drive API V7 三步上传：`request_upload` -> `PUT bytes` -> `commit_upload`。

上传脚本会读取用户记忆中的云文档配置：
- Drive ID、Claw任务文件夹ID、目标子文件夹
- 使用 `/children` 端点获取文件夹内容
- 上传时**不传** `parent_path` 参数

如需上传，将 `automated_security_tester.py` 中的 `upload_cloud=True` 并确保 `cloud_uploader.py` 的路径配置正确。

## 注意事项

- 所有脚本仅依赖 `requests` 库（标准环境已安装）
- SSL 验证在测试中默认关闭（`verify=False`），仅用于测试环境
- `cloud_uploader.py` 需要有效的 WPS 会话才能上传
- 中文字符文件名在 Windows 下兼容，Linux 需确认 locale 设置
