#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动化安全测试主控制器
整合基础漏洞扫描、逻辑漏洞检测、报告生成
可选集成云文档上传
"""

import os
import sys
import json
import time
from datetime import datetime

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from basic_vulnerability_scanner import BasicVulnerabilityScanner
from logic_vulnerability_scanner import LogicVulnerabilityScanner


class AutomatedSecurityTester:
    """自动化安全测试器"""

    def __init__(self, target, target_type="url"):
        self.target = target
        self.target_type = target_type
        self.results = {
            "target": target,
            "target_type": target_type,
            "scan_time": datetime.now().isoformat(),
            "basic_vulnerabilities": [],
            "logic_vulnerabilities": [],
            "summary": {}
        }
        self.basic_scanner = BasicVulnerabilityScanner(target)
        self.logic_scanner = LogicVulnerabilityScanner(target)

    def run_basic_scan(self):
        """运行基础漏洞扫描"""
        print(f"[*] 运行基础漏洞扫描: {self.target}")

        self.basic_scanner.check_sql_injection(self.target)
        self.basic_scanner.check_xss(self.target)
        self.basic_scanner.check_directory_traversal(self.target)

        self.results["basic_vulnerabilities"] = self.basic_scanner.vulnerabilities
        print(f"[OK] 基础扫描完成，发现 {len(self.basic_scanner.vulnerabilities)} 个漏洞")

    def run_logic_scan(self):
        """运行逻辑漏洞扫描"""
        print(f"[*] 运行逻辑漏洞扫描: {self.target}")

        self.logic_scanner.check_price_manipulation(self.target)
        self.logic_scanner.check_quantity_overflow(self.target)
        self.logic_scanner.check_horizontal_privilege_escalation(self.target)
        self.logic_scanner.check_vertical_privilege_escalation(self.target)
        self.logic_scanner.check_coupon_abuse(self.target)
        self.logic_scanner.check_api_rate_limit_bypass(self.target)

        self.results["logic_vulnerabilities"] = self.logic_scanner.vulnerabilities
        print(f"[OK] 逻辑扫描完成，发现 {len(self.logic_scanner.vulnerabilities)} 个漏洞")

    def generate_summary(self):
        """生成总结"""
        all_vulns = self.results["basic_vulnerabilities"] + self.results["logic_vulnerabilities"]
        self.results["summary"] = {
            "total_vulnerabilities": len(all_vulns),
            "high_severity": len([v for v in all_vulns if v.get("severity") == "高危"]),
            "medium_severity": len([v for v in all_vulns if v.get("severity") == "中危"]),
            "low_severity": len([v for v in all_vulns if v.get("severity") == "低危"]),
            "vulnerability_types": list(set([v.get("type") for v in all_vulns]))
        }
        s = self.results["summary"]
        print(f"[OK] 漏洞总数: {s['total_vulnerabilities']} (高危 {s['high_severity']}, 中危 {s['medium_severity']}, 低危 {s['low_severity']})")

    def save_report(self, output_dir=None):
        """保存 JSON 报告"""
        if output_dir is None:
            output_dir = os.path.join(current_dir, "reports")
        os.makedirs(output_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_target = self.target.replace("://", "_").replace("/", "_").replace(":", "_")
        report_filename = f"security_report_{safe_target}_{timestamp}.json"
        report_path = os.path.join(output_dir, report_filename)

        with open(report_path, "w", encoding="utf-8") as f:
            json.dump(self.results, f, ensure_ascii=False, indent=2)

        print(f"[OK] 报告已保存: {report_path}")
        return report_path

    def run_full_scan(self, upload_cloud=False):
        """运行完整扫描流程"""
        print(f"[*] 开始自动化安全测试: {self.target}")
        print(f"[*] 目标类型: {self.target_type}")
        print("=" * 60)

        start_time = time.time()

        self.run_basic_scan()
        self.run_logic_scan()
        self.generate_summary()
        report_path = self.save_report()

        if upload_cloud:
            try:
                from cloud_uploader import CloudDocumentUploader
                uploader = CloudDocumentUploader()
                uploader.upload_with_organization(report_path, self.target)
            except ImportError:
                print("[!] cloud_uploader 不可用，跳过云文档上传")
            except Exception as e:
                print(f"[!] 云文档上传失败: {e}")

        duration = time.time() - start_time
        self.results["summary"]["scan_duration"] = f"{duration:.2f}s"
        print("=" * 60)
        print(f"[OK] 测试完成，耗时 {duration:.2f}s")
        return report_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python automated_security_tester.py <目标URL> [--type url|company|ip] [--no-upload]")
        sys.exit(1)

    target = sys.argv[1]
    ttype = "url"
    no_upload = False

    for i, arg in enumerate(sys.argv[2:], 2):
        if arg == "--type" and i + 1 < len(sys.argv):
            ttype = sys.argv[i + 1]
        elif arg == "--no-upload":
            no_upload = True

    tester = AutomatedSecurityTester(target, ttype)
    tester.run_full_scan(upload_cloud=not no_upload)
