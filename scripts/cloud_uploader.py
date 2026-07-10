#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
云文档上传脚本
将安全测试报告上传到WPS云文档指定文件夹
使用 WPS Drive API V7 三步上传流程
"""

import os
import sys
import json
import requests
from datetime import datetime


class CloudDocumentUploader:
    """WPS云文档上传器"""

    def __init__(self, wps_sid=None):
        """
        初始化上传器
        Args:
            wps_sid: WPS云文档会话ID，如果不提供则尝试从环境变量读取
        """
        self.wps_sid = wps_sid or os.environ.get("wps_sid", "")
        self.tmp_lx_uuid = os.environ.get("TMP_LX_UUID", "")

        if not self.wps_sid:
            print("[!] 未提供 wps_sid，请设置环境变量或传入参数")

        # API 基础配置
        self.api_base = "https://drive.wps.cn/api/v7"
        self.session = requests.Session()
        self.session.headers.update({
            "Cookie": f"wps_sid={self.wps_sid}",
            "Content-Type": "application/json"
        })

        # 默认目标配置（可通过 set_target 修改）
        self.drive_id = "YOUR_DRIVE_ID"
        self.folder_id = ""  # 需要调用 set_target 设置
        self.folder_name = ""

    def set_target(self, folder_id, folder_name="安全测试报告", drive_id="YOUR_DRIVE_ID"):
        """设置上传目标文件夹"""
        self.folder_id = folder_id
        self.folder_name = folder_name
        self.drive_id = drive_id
        return self

    def _get_file_id_by_name(self, folder_id, filename):
        """在指定文件夹中查找文件，返回文件ID"""
        url = f"{self.api_base}/groups/{self.drive_id}/files/{folder_id}/children"
        params = {
            "limit": 100,
            "TMP_LX_UUID": self.tmp_lx_uuid
        }

        try:
            resp = self.session.get(url, params=params)
            data = resp.json()

            if data and "data" in data:
                for item in data["data"]:
                    if item.get("name") == filename:
                        return item.get("id")
            return None
        except Exception as e:
            print(f"[-] 查找文件失败: {e}")
            return None

    def _request_upload(self, file_path, parent_id):
        """三步上传第1步：申请上传地址"""
        url = f"{self.api_base}/files/upload_request"
        filename = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)

        body = {
            "path": f"/{filename}",
            "size": file_size,
            "content_type": self._get_content_type(filename),
            "group_id": self.drive_id,
            "parent_id": parent_id,
            "TMP_LX_UUID": self.tmp_lx_uuid
        }

        resp = self.session.post(url, json=body)
        data = resp.json()

        if data and "data" in data:
            return data["data"]
        return None

    def _put_file(self, upload_url, file_path):
        """三步上传第2步：上传文件字节"""
        with open(file_path, "rb") as f:
            headers = {"Content-Type": "application/octet-stream"}
            resp = requests.put(upload_url, data=f, headers=headers)
            return resp.status_code in (200, 201)

    def _commit_upload(self, upload_info, parent_id):
        """三步上传第3步：确认上传完成"""
        url = f"{self.api_base}/files/upload_complete"
        body = {
            "file_token": upload_info.get("file_token"),
            "name": upload_info.get("name"),
            "size": upload_info.get("size"),
            "content_type": upload_info.get("content_type"),
            "group_id": self.drive_id,
            "parent_id": parent_id,
            "TMP_LX_UUID": self.tmp_lx_uuid
        }

        resp = self.session.post(url, json=body)
        data = resp.json()

        if data and "data" in data:
            return data["data"]
        return None

    def _get_content_type(self, filename):
        """根据文件扩展名返回 Content-Type"""
        ext = os.path.splitext(filename)[1].lower()
        ct_map = {
            ".json": "application/json",
            ".md": "text/markdown",
            ".html": "text/html",
            ".pdf": "application/pdf",
        }
        return ct_map.get(ext, "application/octet-stream")

    def upload_file(self, file_path, parent_id=None):
        """
        上传单个文件到云文档
        Returns: 上传结果 dict 或 None
        """
        if not os.path.exists(file_path):
            print(f"[!] 文件不存在: {file_path}")
            return None

        parent_id = parent_id or self.folder_id
        if not parent_id:
            print("[!] 未设置目标文件夹ID")
            return None

        print(f"[*] 上传文件: {os.path.basename(file_path)}")

        try:
            # 第1步：申请上传地址
            upload_info = self._request_upload(file_path, parent_id)
            if not upload_info:
                print("[-] 申请上传地址失败")
                return None

            # 第2步：上传文件字节
            upload_url = upload_info.get("upload_url") or upload_info.get("put_url")
            if not upload_url:
                print("[-] 未获取到上传地址")
                return None

            if not self._put_file(upload_url, file_path):
                print("[-] 文件上传失败")
                return None

            # 第3步：确认上传完成
            result = self._commit_upload(upload_info, parent_id)
            if result:
                print(f"[OK] 上传成功: {result.get('name')} (ID: {result.get('id')})")
                return result
            else:
                print("[-] 确认上传失败")
                return None

        except Exception as e:
            print(f"[-] 上传出错: {e}")
            return None

    def upload_with_organization(self, report_path, target_name):
        """上传并组织报告（兼容旧接口）"""
        if not self.folder_id:
            print("[!] 未设置目标文件夹，请调用 set_target() 设置")
            return False

        return self.upload_file(report_path) is not None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python cloud_uploader.py <文件路径> [--folder-id <ID>] [--folder-name <名称>]")
        sys.exit(1)

    filepath = sys.argv[1]
    uploader = CloudDocumentUploader()

    # 解析参数
    for i, arg in enumerate(sys.argv[2:], 2):
        if arg == "--folder-id" and i + 1 < len(sys.argv):
            uploader.folder_id = sys.argv[i + 1]
        elif arg == "--folder-name" and i + 1 < len(sys.argv):
            uploader.folder_name = sys.argv[i + 1]

    if uploader.upload_file(filepath):
        print("[OK] 上传完成")
    else:
        print("[!] 上传失败")
