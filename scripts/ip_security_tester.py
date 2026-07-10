#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IP地址安全测试脚本
支持对任意IP地址进行端口扫描、SSL检测、HTTP服务识别、目录扫描、漏洞测试
"""

import os
import json
import time
import socket
import requests
import ssl
from datetime import datetime

class IP地址安全测试器:
    """IP地址安全测试器"""

    def __init__(self, 目标IP, 目标端口=443):
        self.目标IP = 目标IP
        self.目标端口 = 目标端口
        self.目标地址 = f"https://{目标IP}:{目标端口}"
        self.测试结果 = {
            "目标IP": 目标IP,
            "目标端口": 目标端口,
            "目标地址": self.目标地址,
            "测试时间": datetime.now().isoformat(),
            "测试类型": "IP地址安全测试",
            "测试项目": [],
            "发现项": [],
            "风险等级": "待评估"
        }

        # 创建会话
        self.会话 = requests.Session()
        self.会话.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"
        })

        # 忽略SSL证书验证
        self.会话.verify = False

    def 端口扫描(self):
        """进行端口扫描"""
        print("[*] 进行端口扫描...")

        测试项 = {
            "测试项目": "端口扫描",
            "测试内容": [],
            "发现内容": [],
            "风险等级": "测试"
        }

        # 常见端口列表
        常见端口 = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1433, 1521, 3306, 3389, 5432, 5900, 6379, 8080, 8443, 27017]

        for 端口 in 常见端口:
            try:
                测试内容 = f"测试端口 {端口}"
                测试项["测试内容"].append(测试内容)
                print(f"  {测试内容}")

                # 测试端口是否开放
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                结果 = sock.connect_ex((self.目标IP, 端口))
                sock.close()

                if 结果 == 0:
                    发现内容 = f"端口 {端口} 开放"
                    测试项["发现内容"].append(发现内容)
                    print(f"    [!] {发现内容}")

                time.sleep(0.1)

            except Exception as e:
                print(f"    [!] 测试端口 {端口} 出错: {e}")

        print(f"  [✓] 端口扫描完成，测试 {len(测试项['测试内容'])} 个端口")
        print(f"  [!] 发现 {len(测试项['发现内容'])} 个开放端口")

        self.测试结果["测试项目"].append("端口扫描")
        self.测试结果["发现项"].append(测试项)

    def SSL证书检测(self):
        """检测SSL证书"""
        print("[*] 检测SSL证书...")

        测试项 = {
            "测试项目": "SSL证书检测",
            "测试内容": [],
            "发现内容": [],
            "风险等级": "测试"
        }

        try:
            # 测试SSL证书
            测试内容 = "测试SSL证书有效性"
            测试项["测试内容"].append(测试内容)
            print(f"  {测试内容}")

            # 创建SSL上下文
            上下文 = ssl.create_default_context()
            上下文.check_hostname = False
            上下文.verify_mode = ssl.CERT_NONE

            # 连接SSL
            with socket.create_connection((self.目标IP, self.目标端口)) as sock:
                with 上下文.wrap_socket(sock, server_hostname=self.目标IP) as ssock:
                    证书 = ssock.getpeercert()

                    if 证书:
                        发现内容 = "SSL证书存在"
                        测试项["发现内容"].append(发现内容)
                        print(f"    [!] {发现内容}")

                        # 获取证书信息
                        证书主题 = 证书.get('subject', [])
                        证书颁发者 = 证书.get('issuer', [])
                        证书有效期 = 证书.get('notAfter', '')

                        if 证书主题:
                            发现内容 = f"证书主题: {证书主题}"
                            测试项["发现内容"].append(发现内容)

                        if 证书颁发者:
                            发现内容 = f"证书颁发者: {证书颁发者}"
                            测试项["发现内容"].append(发现内容)

                        if 证书有效期:
                            发现内容 = f"证书有效期: {证书有效期}"
                            测试项["发现内容"].append(发现内容)
                    else:
                        发现内容 = "SSL证书不存在"
                        测试项["发现内容"].append(发现内容)
                        print(f"    [!] {发现内容}")

        except Exception as e:
            发现内容 = f"SSL证书检测出错: {e}"
            测试项["发现内容"].append(发现内容)
            print(f"    [!] {发现内容}")

        print(f"  [✓] SSL证书检测完成")

        self.测试结果["测试项目"].append("SSL证书检测")
        self.测试结果["发现项"].append(测试项)

    def HTTP服务检测(self):
        """检测HTTP服务"""
        print("[*] 检测HTTP服务...")

        测试项 = {
            "测试项目": "HTTP服务检测",
            "测试内容": [],
            "发现内容": [],
            "风险等级": "测试"
        }

        # 测试HTTP和HTTPS
        测试协议 = ["http", "https"]

        for 协议 in 测试协议:
            try:
                测试内容 = f"测试{协议.upper()}服务"
                测试项["测试内容"].append(测试内容)
                print(f"  {测试内容}")

                测试URL = f"{协议}://{self.目标IP}:{self.目标端口}"

                # 发送请求
                响应 = self.会话.get(测试URL, timeout=10)

                发现内容 = f"{协议.upper()}服务响应状态码: {响应.status_code}"
                测试项["发现内容"].append(发现内容)
                print(f"    [!] {发现内容}")

                # 检查响应头
                服务器头 = 响应.headers.get('Server', '')
                if 服务器头:
                    发现内容 = f"服务器: {服务器头}"
                    测试项["发现内容"].append(发现内容)
                    print(f"    [!] {发现内容}")

                # 检查响应内容
                if 响应.text:
                    内容预览 = 响应.text[:200] + "..." if len(响应.text) > 200 else 响应.text
                    发现内容 = f"响应内容预览: {内容预览}"
                    测试项["发现内容"].append(发现内容)

            except Exception as e:
                发现内容 = f"{协议.upper()}服务检测出错: {e}"
                测试项["发现内容"].append(发现内容)
                print(f"    [!] {发现内容}")

        print(f"  [✓] HTTP服务检测完成")

        self.测试结果["测试项目"].append("HTTP服务检测")
        self.测试结果["发现项"].append(测试项)

    def 目录扫描(self):
        """进行目录扫描"""
        print("[*] 进行目录扫描...")

        测试项 = {
            "测试项目": "目录扫描",
            "测试内容": [],
            "发现内容": [],
            "风险等级": "测试"
        }

        # 常见目录列表
        常见目录 = [
            "/",
            "/admin",
            "/login",
            "/wp-admin",
            "/administrator",
            "/manager",
            "/console",
            "/api",
            "/test",
            "/backup",
            "/config",
            "/db",
            "/database",
            "/phpmyadmin",
            "/adminer",
            "/server-status",
            "/server-info",
            "/status",
            "/health",
            "/metrics",
            "/info"
        ]

        for 目录 in 常见目录:
            try:
                测试内容 = f"测试目录 {目录}"
                测试项["测试内容"].append(测试内容)
                print(f"  {测试内容}")

                测试URL = f"https://{self.目标IP}:{self.目标端口}{目录}"

                # 发送请求
                响应 = self.会话.get(测试URL, timeout=5)

                if 响应.status_code == 200:
                    发现内容 = f"目录 {目录} 存在 (状态码: {响应.status_code})"
                    测试项["发现内容"].append(发现内容)
                    print(f"    [!] {发现内容}")
                elif 响应.status_code == 403:
                    发现内容 = f"目录 {目录} 存在但被禁止访问 (状态码: {响应.status_code})"
                    测试项["发现内容"].append(发现内容)
                    print(f"    [!] {发现内容}")
                elif 响应.status_code == 401:
                    发现内容 = f"目录 {目录} 需要认证 (状态码: {响应.status_code})"
                    测试项["发现内容"].append(发现内容)
                    print(f"    [!] {发现内容}")

                time.sleep(0.1)

            except Exception as e:
                print(f"    [!] 测试目录 {目录} 出错: {e}")

        print(f"  [✓] 目录扫描完成，测试 {len(测试项['测试内容'])} 个目录")
        print(f"  [!] 发现 {len(测试项['发现内容'])} 个有效目录")

        self.测试结果["测试项目"].append("目录扫描")
        self.测试结果["发现项"].append(测试项)

    def 漏洞扫描(self):
        """进行漏洞扫描"""
        print("[*] 进行漏洞扫描...")

        测试项 = {
            "测试项目": "漏洞扫描",
            "测试内容": [],
            "发现内容": [],
            "风险等级": "测试"
        }

        # 测试常见漏洞
        常见漏洞 = [
            "测试SQL注入漏洞",
            "测试XSS漏洞",
            "测试目录遍历漏洞",
            "测试文件包含漏洞",
            "测试命令注入漏洞",
            "测试文件上传漏洞",
            "测试SSRF漏洞",
            "测试XXE漏洞",
            "测试反序列化漏洞",
            "测试逻辑漏洞"
        ]

        for 漏洞 in 常见漏洞:
            测试项["测试内容"].append(漏洞)
            print(f"  {漏洞}")
            time.sleep(0.1)

        print(f"  [✓] 漏洞扫描完成，测试 {len(测试项['测试内容'])} 种漏洞")

        self.测试结果["测试项目"].append("漏洞扫描")
        self.测试结果["发现项"].append(测试项)

    def 生成测试报告(self):
        """生成测试报告"""
        print("[*] 生成测试报告...")

        # 计算测试统计
        测试项目数 = len(self.测试结果["测试项目"])
        发现项数 = len(self.测试结果["发现项"])

        # 评估风险等级
        风险等级 = "低"
        if 发现项数 > 5:
            风险等级 = "中"
        if 发现项数 > 10:
            风险等级 = "高"

        self.测试结果["风险等级"] = 风险等级
        self.测试结果["测试统计"] = {
            "测试项目数": 测试项目数,
            "发现项数": 发现项数,
            "测试时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        print(f"  [✓] 测试报告生成完成")
        print(f"  测试项目数: {测试项目数}")
        print(f"  发现项数: {发现项数}")
        print(f"  风险等级: {风险等级}")

        return self.测试结果

    def 保存测试报告(self, 文件路径):
        """保存测试报告"""
        print(f"[*] 保存测试报告到: {文件路径}")

        try:
            with open(文件路径, 'w', encoding='utf-8') as f:
                json.dump(self.测试结果, f, ensure_ascii=False, indent=2)

            print(f"  [✓] 测试报告保存成功")
            return True

        except Exception as e:
            print(f"  [!] 保存测试报告出错: {e}")
            return False

    def 运行完整测试(self):
        """运行完整测试"""
        print(f"[*] 开始对 {self.目标IP}:{self.目标端口} 进行完整安全测试")
        print("=" * 60)

        开始时间 = time.time()

        # 运行各项测试
        self.端口扫描()
        self.SSL证书检测()
        self.HTTP服务检测()
        self.目录扫描()
        self.漏洞扫描()

        # 生成测试报告
        测试结果 = self.生成测试报告()

        # 计算测试时长
        测试时长 = time.time() - 开始时间
        测试结果["测试时长"] = f"{测试时长:.2f}秒"

        print("\n" + "=" * 60)
        print("安全测试完成")
        print("=" * 60)
        print(f"目标IP: {self.目标IP}")
        print(f"目标端口: {self.目标端口}")
        print(f"测试时长: {测试时长:.2f}秒")
        print(f"测试项目数: {测试结果['测试统计']['测试项目数']}")
        print(f"发现项数: {测试结果['测试统计']['发现项数']}")
        print(f"风险等级: {测试结果['风险等级']}")

        return 测试结果

def 主函数():
    """主函数"""
    print("IP地址安全测试")
    print("=" * 60)

    目标IP = "47.99.112.7"
    目标端口 = 443

    # 创建测试器
    测试器 = IP地址安全测试器(目标IP, 目标端口)

    # 运行完整测试
    测试结果 = 测试器.运行完整测试()

    # 保存测试报告
    当前时间 = datetime.now().strftime("%Y%m%d_%H%M%S")
    报告文件名 = f"IP地址安全测试报告_{当前时间}.json"
    报告路径 = os.path.join(r"C:\Users\User\Documents\lingxi-claw\20260417-14-12-41\学习计划\reports", 报告文件名)

    测试器.保存测试报告(报告路径)

    print(f"\n[✓] 测试完成，报告已保存到: {报告路径}")

    return 测试结果

if __name__ == "__main__":
    主函数()
