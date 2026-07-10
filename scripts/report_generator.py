#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
通用报告模板
支持多种格式的安全测试报告生成
作者: 自动化安全测试系统
版本: 1.0
"""

import os
import json
import time
import requests
from datetime import datetime
from urllib.parse import urlparse

class 通用报告生成器:
    """通用报告生成器，支持多种格式的报告生成"""

    def __init__(self, 目标地址, 测试类型, 测试结果=None):
        """
        初始化报告生成器

        参数:
            目标地址: 目标URL或IP地址
            测试类型: 测试类型（安全测试、漏洞检测、渗透测试等）
            测试结果: 测试结果数据（字典格式）
        """
        self.目标地址 = 目标地址
        self.测试类型 = 测试类型
        self.测试结果 = 测试结果 or {}
        self.报告数据 = {
            "报告标题": f"{测试类型}报告",
            "目标地址": 目标地址,
            "测试类型": 测试类型,
            "生成时间": datetime.now().isoformat(),
            "报告内容": {},
            "报告格式": "JSON",
            "报告状态": "进行中"
        }

        # 解析目标地址
        if "://" in 目标地址:
            self.目标URL = 目标地址
            self.目标主机 = urlparse(目标地址).hostname
            self.目标端口 = urlparse(目标地址).port or (443 if "https" in 目标地址 else 80)
        else:
            self.目标主机 = 目标地址
            self.目标端口 = 443
            self.目标URL = f"https://{目标地址}:{目标端口}"

    def 生成JSON报告(self):
        """生成JSON格式报告"""
        print("[*] 生成JSON格式报告...")

        报告内容 = {
            "报告信息": {
                "报告标题": self.报告数据["报告标题"],
                "目标地址": self.目标地址,
                "测试类型": self.测试类型,
                "生成时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "报告版本": "1.0"
            },
            "测试摘要": {
                "测试目标": self.目标地址,
                "测试类型": self.测试类型,
                "测试时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "测试状态": "完成"
            },
            "测试结果": self.测试结果,
            "风险评估": {
                "风险等级": "待评估",
                "风险描述": "根据测试结果评估风险等级",
                "修复建议": "根据漏洞类型提供修复建议"
            },
            "修复建议": {
                "紧急修复": "需要立即修复的漏洞",
                "重要修复": "需要尽快修复的漏洞",
                "一般修复": "可以计划修复的漏洞"
            },
            "附录": {
                "测试工具": "自动化安全测试系统",
                "测试人员": "安全测试工程师",
                "联系方式": "安全团队"
            }
        }

        # 评估风险等级
        if self.测试结果:
            发现数 = len(self.测试结果.get("发现项", []))
            if 发现数 > 10:
                报告内容["风险评估"]["风险等级"] = "高危"
            elif 发现数 > 5:
                报告内容["风险评估"]["风险等级"] = "中危"
            else:
                报告内容["风险评估"]["风险等级"] = "低危"

        print(f"  [✓] JSON报告生成完成")

        self.报告数据["报告内容"] = 报告内容
        self.报告数据["报告格式"] = "JSON"
        return 报告内容

    def 生成Markdown报告(self):
        """生成Markdown格式报告"""
        print("[*] 生成Markdown格式报告...")

        # 生成报告内容
        报告内容 = f"""# {self.报告数据['报告标题']}

## 一、报告概述

### 1.1 基本信息
- **报告标题**: {self.报告数据['报告标题']}
- **目标地址**: {self.目标地址}
- **测试类型**: {self.测试类型}
- **生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **报告版本**: 1.0

### 1.2 测试摘要
本次测试针对目标地址 `{self.目标地址}` 进行{self.测试类型}，测试时间为 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}。

## 二、测试结果

### 2.1 测试项目
"""

        # 添加测试结果
        if self.测试结果:
            发现项 = self.测试结果.get("发现项", [])
            if 发现项:
                报告内容 += f"本次测试共发现 {len(发现项)} 个安全问题：\n\n"

                for i, 发现 in enumerate(发现项, 1):
                    报告内容 += f"#### 2.1.{i} {发现.get('测试项目', '未知项目')}\n"
                    报告内容 += f"- **风险等级**: {发现.get('风险等级', '未知')}\n"

                    发现内容 = 发现.get('发现内容', [])
                    if 发现内容:
                        报告内容 += f"- **发现内容**: {len(发现内容)} 项\n"
                        for 内容 in 发现内容[:5]:  # 只显示前5项
                            报告内容 += f"  - {内容}\n"
                        if len(发现内容) > 5:
                            报告内容 += f"  - ... 等共{len(发现内容)}项\n"
                    报告内容 += "\n"
            else:
                报告内容 += "本次测试未发现安全问题。\n\n"
        else:
            报告内容 += "本次测试未提供详细结果。\n\n"

        # 添加风险评估
        报告内容 += """## 三、风险评估

### 3.1 风险等级
根据测试结果，本次测试的风险等级评估如下：

- **高危**: 需要立即修复的漏洞
- **中危**: 需要尽快修复的漏洞
- **低危**: 可以计划修复的漏洞
- **信息**: 仅供参考的信息

### 3.2 风险描述
"""

        # 根据测试结果评估风险
        if self.测试结果:
            发现数 = len(self.测试结果.get("发现项", []))
            if 发现数 > 10:
                报告内容 += "本次测试发现多个安全问题，风险等级为**高危**，需要立即修复。\n\n"
            elif 发现数 > 5:
                报告内容 += "本次测试发现一些安全问题，风险等级为**中危**，需要尽快修复。\n\n"
            else:
                报告内容 += "本次测试发现少量安全问题，风险等级为**低危**，可以计划修复。\n\n"
        else:
            报告内容 += "本次测试未提供详细结果，无法评估风险等级。\n\n"

        # 添加修复建议
        报告内容 += """## 四、修复建议

### 4.1 紧急修复
对于高危漏洞，建议立即采取以下措施：

1. **立即修复**: 对于高危漏洞，应立即进行修复
2. **临时缓解**: 如果无法立即修复，应采取临时缓解措施
3. **监控加强**: 加强对相关系统的监控

### 4.2 重要修复
对于中危漏洞，建议尽快采取以下措施：

1. **计划修复**: 制定修复计划，尽快进行修复
2. **风险评估**: 评估漏洞可能带来的风险
3. **测试验证**: 修复后进行测试验证

### 4.3 一般修复
对于低危漏洞，建议采取以下措施：

1. **定期修复**: 在定期维护时进行修复
2. **风险评估**: 评估漏洞可能带来的风险
3. **文档记录**: 记录漏洞信息和修复情况

## 五、总结

### 5.1 测试总结
本次测试针对目标地址 `{}` 进行{}，测试时间为 {}。测试内容包括漏洞检测、风险评估和修复建议。

### 5.2 主要发现
""".format(self.目标地址, self.测试类型, datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

        # 添加主要发现
        if self.测试结果:
            发现项 = self.测试结果.get("发现项", [])
            if 发现项:
                报告内容 += f"本次测试共发现 {len(发现项)} 个安全问题，主要发现包括：\n\n"

                for i, 发现 in enumerate(发现项[:3], 1):  # 只显示前3个
                    报告内容 += f"{i}. {发现.get('测试项目', '未知项目')}: {发现.get('风险等级', '未知')}风险\n"
                报告内容 += "\n"
            else:
                报告内容 += "本次测试未发现安全问题。\n\n"
        else:
            报告内容 += "本次测试未提供详细结果。\n\n"

        # 添加附录
        报告内容 += f"""## 六、附录

### 6.1 测试信息
- **测试工具**: 自动化安全测试系统
- **测试人员**: 安全测试工程师
- **测试时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **报告版本**: 1.0

### 6.2 联系方式
如有任何问题或需要进一步的信息，请联系安全团队。

---

**报告生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**报告生成工具**: 自动化安全测试系统
**测试目标**: {self.目标地址}
"""

        print(f"  [✓] Markdown报告生成完成")

        self.报告数据["报告内容"] = 报告内容
        self.报告数据["报告格式"] = "Markdown"
        return 报告内容

    def 生成HTML报告(self):
        """生成HTML格式报告"""
        print("[*] 生成HTML格式报告...")

        # 生成HTML报告内容
        报告内容 = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.报告数据['报告标题']}</title>
    <style>
        body {{
            font-family: 'Microsoft YaHei', Arial, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
        }}
        h3 {{
            color: #7f8c8d;
        }}
        .info {{
            background-color: #ecf0f1;
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
        }}
        .risk-high {{
            color: #e74c3c;
            font-weight: bold;
        }}
        .risk-medium {{
            color: #f39c12;
            font-weight: bold;
        }}
        .risk-low {{
            color: #27ae60;
            font-weight: bold;
        }}
        .finding {{
            border-left: 4px solid #3498db;
            padding-left: 15px;
            margin: 15px 0;
        }}
        .footer {{
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #bdc3c7;
            color: #7f8c8d;
            font-size: 0.9em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{self.报告数据['报告标题']}</h1>

        <div class="info">
            <p><strong>目标地址:</strong> {self.目标地址}</p>
            <p><strong>测试类型:</strong> {self.测试类型}</p>
            <p><strong>生成时间:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>

        <h2>一、报告概述</h2>
        <p>本次测试针对目标地址 <code>{self.目标地址}</code> 进行{self.测试类型}，测试时间为 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}。</p>

        <h2>二、测试结果</h2>
"""

        # 添加测试结果
        if self.测试结果:
            发现项 = self.测试结果.get("发现项", [])
            if 发现项:
                报告内容 += f"        <p>本次测试共发现 <strong>{len(发现项)}</strong> 个安全问题：</p>\n"

                for i, 发现 in enumerate(发现项, 1):
                    风险等级 = 发现.get('风险等级', '未知')
                    风险类名 = f"risk-{风险等级.lower()}" if 风险等级 in ['高', '中', '低'] else ''

                    报告内容 += f"""        <div class="finding">
            <h3>2.1.{i} {发现.get('测试项目', '未知项目')}</h3>
            <p><strong>风险等级:</strong> <span class="{风险类名}">{风险等级}</span></p>
"""

                    发现内容 = 发现.get('发现内容', [])
                    if 发现内容:
                        报告内容 += f"            <p><strong>发现内容:</strong> {len(发现内容)} 项</p>\n"
                        报告内容 += "            <ul>\n"
                        for 内容 in 发现内容[:5]:  # 只显示前5项
                            报告内容 += f"                <li>{内容}</li>\n"
                        if len(发现内容) > 5:
                            报告内容 += f"                <li>... 等共{len(发现内容)}项</li>\n"
                        报告内容 += "            </ul>\n"
                    报告内容 += "        </div>\n"
            else:
                报告内容 += "        <p>本次测试未发现安全问题。</p>\n"
        else:
            报告内容 += "        <p>本次测试未提供详细结果。</p>\n"

        # 添加风险评估
        报告内容 += """
        <h2>三、风险评估</h2>
        <p>根据测试结果，本次测试的风险等级评估如下：</p>
        <ul>
            <li><strong class="risk-high">高危</strong>: 需要立即修复的漏洞</li>
            <li><strong class="risk-medium">中危</strong>: 需要尽快修复的漏洞</li>
            <li><strong class="risk-low">低危</strong>: 可以计划修复的漏洞</li>
            <li><strong>信息</strong>: 仅供参考的信息</li>
        </ul>
"""

        # 根据测试结果评估风险
        if self.测试结果:
            发现数 = len(self.测试结果.get("发现项", []))
            if 发现数 > 10:
                报告内容 += '        <p>本次测试发现多个安全问题，风险等级为<strong class="risk-high">高危</strong>，需要立即修复。</p>\n'
            elif 发现数 > 5:
                报告内容 += '        <p>本次测试发现一些安全问题，风险等级为<strong class="risk-medium">中危</strong>，需要尽快修复。</p>\n'
            else:
                报告内容 += '        <p>本次测试发现少量安全问题，风险等级为<strong class="risk-low">低危</strong>，可以计划修复。</p>\n'
        else:
            报告内容 += "        <p>本次测试未提供详细结果，无法评估风险等级。</p>\n"

        # 添加修复建议
        报告内容 += """
        <h2>四、修复建议</h2>

        <h3>4.1 紧急修复</h3>
        <p>对于高危漏洞，建议立即采取以下措施：</p>
        <ol>
            <li><strong>立即修复</strong>: 对于高危漏洞，应立即进行修复</li>
            <li><strong>临时缓解</strong>: 如果无法立即修复，应采取临时缓解措施</li>
            <li><strong>监控加强</strong>: 加强对相关系统的监控</li>
        </ol>

        <h3>4.2 重要修复</h3>
        <p>对于中危漏洞，建议尽快采取以下措施：</p>
        <ol>
            <li><strong>计划修复</strong>: 制定修复计划，尽快进行修复</li>
            <li><strong>风险评估</strong>: 评估漏洞可能带来的风险</li>
            <li><strong>测试验证</strong>: 修复后进行测试验证</li>
        </ol>

        <h3>4.3 一般修复</h3>
        <p>对于低危漏洞，建议采取以下措施：</p>
        <ol>
            <li><strong>定期修复</strong>: 在定期维护时进行修复</li>
            <li><strong>风险评估</strong>: 评估漏洞可能带来的风险</li>
            <li><strong>文档记录</strong>: 记录漏洞信息和修复情况</li>
        </ol>

        <h2>五、总结</h2>
"""

        # 添加总结
        if self.测试结果:
            发现项 = self.测试结果.get("发现项", [])
            if 发现项:
                报告内容 += f"        <p>本次测试共发现 <strong>{len(发现项)}</strong> 个安全问题，主要发现包括：</p>\n"
                报告内容 += "        <ul>\n"
                for i, 发现 in enumerate(发现项[:3], 1):  # 只显示前3个
                    报告内容 += f"            <li>{发现.get('测试项目', '未知项目')}: {发现.get('风险等级', '未知')}风险</li>\n"
                报告内容 += "        </ul>\n"
            else:
                报告内容 += "        <p>本次测试未发现安全问题。</p>\n"
        else:
            报告内容 += "        <p>本次测试未提供详细结果。</p>\n"

        # 添加附录
        报告内容 += f"""
        <div class="footer">
            <h2>六、附录</h2>
            <p><strong>测试工具:</strong> 自动化安全测试系统</p>
            <p><strong>测试人员:</strong> 安全测试工程师</p>
            <p><strong>测试时间:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p><strong>报告版本:</strong> 1.0</p>
            <p><strong>报告生成时间:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
    </div>
</body>
</html>
"""

        print(f"  [✓] HTML报告生成完成")

        self.报告数据["报告内容"] = 报告内容
        self.报告数据["报告格式"] = "HTML"
        return 报告内容

    def 保存报告(self, 文件路径, 报告格式="JSON"):
        """保存报告"""
        print(f"[*] 保存{报告格式}格式报告到: {文件路径}")

        try:
            # 根据格式生成报告内容
            if 报告格式.upper() == "JSON":
                报告内容 = self.生成JSON报告()
                写入内容 = json.dumps(报告内容, ensure_ascii=False, indent=2)
            elif 报告格式.upper() == "MARKDOWN":
                报告内容 = self.生成Markdown报告()
                写入内容 = 报告内容
            elif 报告格式.upper() == "HTML":
                报告内容 = self.生成HTML报告()
                写入内容 = 报告内容
            else:
                print(f"  [!] 不支持的报告格式: {报告格式}")
                return False

            # 确保目录存在
            目录 = os.path.dirname(文件路径)
            if 目录 and not os.path.exists(目录):
                os.makedirs(目录, exist_ok=True)

            # 写入文件
            with open(文件路径, 'w', encoding='utf-8') as f:
                f.write(写入内容)

            print(f"  [✓] 报告保存成功")
            print(f"  文件大小: {os.path.getsize(文件路径)} 字节")
            return True

        except Exception as e:
            print(f"  [!] 保存报告出错: {e}")
            return False

    def 批量生成报告(self, 输出目录, 报告格式列表=None):
        """批量生成多种格式的报告"""
        print(f"[*] 批量生成报告到: {输出目录}")

        if 报告格式列表 is None:
            报告格式列表 = ["JSON", "MARKDOWN", "HTML"]

        报告文件列表 = []
        当前时间 = datetime.now().strftime("%Y%m%d_%H%M%S")

        for 格式 in 报告格式列表:
            try:
                # 生成文件名
                格式扩展名 = {
                    "JSON": ".json",
                    "MARKDOWN": ".md",
                    "HTML": ".html"
                }.get(格式.upper(), ".txt")

                文件名 = f"安全测试报告_{当前时间}{格式扩展名}"
                文件路径 = os.path.join(输出目录, 文件名)

                # 保存报告
                if self.保存报告(文件路径, 格式):
                    报告文件列表.append({
                        "格式": 格式,
                        "文件路径": 文件路径,
                        "文件名": 文件名,
                        "文件大小": os.path.getsize(文件路径)
                    })

            except Exception as e:
                print(f"  [!] 生成{格式}格式报告失败: {e}")

        print(f"  [✓] 批量生成完成，生成 {len(报告文件列表)} 种格式报告")

        return 报告文件列表

def 主函数():
    """主函数"""
    print("通用报告模板")
    print("=" * 60)

    # 示例使用
    目标地址 = "https://example.com"
    测试类型 = "安全测试"
    测试结果 = {
        "目标地址": "https://example.com",
        "测试时间": datetime.now().isoformat(),
        "测试类型": "安全测试",
        "测试项目": ["漏洞检测", "风险评估"],
        "发现项": [
            {
                "测试项目": "SQL注入检测",
                "发现内容": ["发现SQL注入漏洞"],
                "风险等级": "高"
            },
            {
                "测试项目": "XSS检测",
                "发现内容": ["发现XSS漏洞"],
                "风险等级": "中"
            }
        ],
        "风险等级": "中"
    }

    # 创建报告生成器
    报告生成器 = 通用报告生成器(目标地址, 测试类型, 测试结果)

    # 批量生成报告
    输出目录 = r"C:\Users\User\Documents\lingxi-claw\20260417-14-12-41\学习计划\reports"
    报告文件列表 = 报告生成器.批量生成报告(输出目录, ["JSON", "MARKDOWN", "HTML"])

    print(f"\n[✓] 报告生成完成:")
    for 报告文件 in 报告文件列表:
        print(f"  {报告文件['格式']}格式: {报告文件['文件路径']}")
        print(f"    文件大小: {报告文件['文件大小']} 字节")

    return 报告文件列表

if __name__ == "__main__":
    主函数()
