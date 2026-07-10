# 报告格式规范

安全测试报告的三种输出格式规范。

## JSON 格式

```json
{
  "target": "目标地址",
  "target_type": "url/ip",
  "scan_time": "ISO时间戳",
  "basic_vulnerabilities": [
    {
      "type": "SQL注入/XSS/目录遍历/...",
      "url": "存在漏洞的URL",
      "payload": "使用的payload",
      "evidence": "判定依据",
      "severity": "高危/中危/低危"
    }
  ],
  "logic_vulnerabilities": [
    {
      "type": "价格篡改/越权/...",
      "url": "存在漏洞的URL",
      "parameter": "相关参数",
      "test_value": "测试值",
      "severity": "高危/中危/低危"
    }
  ],
  "summary": {
    "total_vulnerabilities": 0,
    "high_severity": 0,
    "medium_severity": 0,
    "low_severity": 0,
    "vulnerability_types": [],
    "scan_duration": "秒"
  }
}
```

## Markdown 格式

```markdown
# 安全测试报告

## 基本信息
- 目标: 目标地址
- 测试时间: 时间
- 测试类型: 类型

## 测试结果
### 漏洞名称
- 发现内容: 描述
- 风险等级: 高危/中危/低危
- URL: 具体URL
- Payload: 使用payload

## 总结
- 测试项目数
- 发现漏洞数
- 高危/中危/低危统计

## 建议
1. 针对性修复建议
```

## HTML 格式

由 report_generator.py 自动生成，包含：
- 页面标题和测试概览
- 风险等级统计图表区域
- 按严重程度排序的漏洞列表
- 每个漏洞的详情和建议
