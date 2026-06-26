get-branch-commit.py----查看分支最新提交
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitLab分支最新提交信息获取脚本
用法: python get_branch_commit.py <分支名称> <项目名称1> [项目名称2] ... --token <GitLab Token>
示例: 
  python get_branch_commit.py master txbk_scf_ar --token glpat-xxxxx
  python get_branch_commit.py master http://10.240.244.14/ncpc_config http://10.240.244.14/ncpc_web --token glpat-xxxxx
"""

import sys
import json
import urllib.request
import urllib.parse
import urllib.error
import argparse
from datetime import datetime, timezone, timedelta
import re

# GitLab配置
GITLAB_URL = "http://10.240.244.14"

def load_project_data():
    """从gitrepo.json加载项目数据"""
    try:
        with open('gitrepo.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("错误: 找不到gitrepo.json文件")
        sys.exit(1)
    except json.JSONDecodeError:
        print("错误: gitrepo.json文件格式不正确")
        sys.exit(1)

def find_project_id(project_name, projects_data):
    """根据项目名称查找项目ID"""
    for project in projects_data:
        if project['name'] == project_name:
            return project['id']
    return None

def extract_project_name(project_input):
    """
    从项目输入中提取项目名称
    如果输入包含 http://，则提取最后一个 / 后面的部分作为项目名称
    否则直接返回原输入
    """
    if 'http://' in project_input:
        # 提取最后一个 / 后面的部分
        return project_input.split('/')[-1]
    else:
        return project_input

def get_latest_commit(project_id, branch_name, token):
    """获取指定分支的最新提交信息"""
    url = f"{GITLAB_URL}/api/v4/projects/{project_id}/repository/commits"
    
    # 构建查询参数，只获取最新的一个提交
    params = {
        'ref_name': branch_name,
        'per_page': 1
    }
    
    query_string = urllib.parse.urlencode(params)
    full_url = f"{url}?{query_string}"

    req = urllib.request.Request(full_url)
    req.add_header('PRIVATE-TOKEN', token)
    
    try:
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                commits_data = json.loads(response.read().decode('utf-8'))
                if commits_data:
                    return True, commits_data[0]  # 返回第一个（最新的）提交
                else:
                    return False, "分支没有提交记录"
            else:
                return False, f"获取提交信息失败，状态码: {response.status}"
    except urllib.error.HTTPError as e:
        error_msg = e.read().decode('utf-8')
        return False, f"HTTP错误 {e.code}: {error_msg}"
    except urllib.error.URLError as e:
        return False, f"网络错误: {e.reason}"

def format_datetime(iso_datetime):
    """格式化ISO时间字符串，转换为北京时间（UTC+8）"""
    if not iso_datetime or iso_datetime == 'N/A':
        return 'N/A'
    
    try:
        # 调试：打印原始时间字符串
        # print(f"原始时间字符串: {iso_datetime}")
        
        # 提取时间部分
        match = re.match(r'(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})(?:\.\d+)?([+-]\d{2}:\d{2}|Z)?', iso_datetime)
        if not match:
            return iso_datetime
            
        time_str, tz_str = match.groups()
# 如果没有时区信息，默认为UTC
        if not tz_str or tz_str == 'Z':
            tz_str = '+00:00'
        
        # 创建基础时间对象
        dt = datetime.strptime(time_str, "%Y-%m-%dT%H:%M:%S")
        
        # 解析时区偏移
        tz_sign = 1 if tz_str[0] == '+' else -1
        tz_hours = int(tz_str[1:3])
        tz_minutes = int(tz_str[4:6])
        tz_offset = timedelta(hours=tz_hours, minutes=tz_minutes) * tz_sign
        
        # 创建带有时区信息的时间对象
        dt = dt.replace(tzinfo=timezone(tz_offset))
        
        # 转换为北京时间（UTC+8）
        beijing_tz = timezone(timedelta(hours=8))
        beijing_time = dt.astimezone(beijing_tz)
        
        # 格式化为目标字符串
        return beijing_time.strftime("%Y年%m月%d日 %H:%M:%S")
    except Exception as e:
        # 如果解析失败，返回原始字符串
        print(f"时间解析错误: {e}")
        return iso_datetime

def display_latest_commit(commit_data, branch_name):
    """显示最新提交信息"""
    if not commit_data:
        print(f"分支 '{branch_name}' 暂无提交记录")
        return
    
    commit_id = commit_data.get('id', 'N/A')
    short_commit_id = commit_id[:8] if commit_id != 'N/A' else 'N/A'
    commit_time = format_datetime(commit_data.get('committed_date', 'N/A'))
    author_name = commit_data.get('author_name', 'N/A')
    author_email = commit_data.get('author_email', 'N/A')
    message = commit_data.get('title', 'N/A')
    
    print(f"     最新提交信息:")
    print(f"     提交ID: {commit_id}")
    print(f"     短ID: {short_commit_id}")
    print("-" * 66)  # 分隔线
    print(f"     提交时间: {commit_time}")
    print("-" * 66 + "\n")  # 一条不够，再来一条分隔线
    # print(f"     作者: {author_name} <{author_email}>")
    # print(f"     提交信息: {message}")

def main():
    # 设置命令行参数解析
    parser = argparse.ArgumentParser(
        description='GitLab分支最新提交信息获取脚本',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
示例:
  python get_branch_commit.py master txbk_scf_ar --token glpat-xxxxx
  python get_branch_commit.py BHtest.1.2 txbk_scf_ar project2 --token glpat-xxxxx
  python get_branch_commit.py master http://10.240.244.14/ncpc_config http://10.240.244.14/ncpc_web --token glpat-xxxxx

        '''
    )
    
    parser.add_argument('branch_name', help='分支名称')
    parser.add_argument('projects', nargs='+', help='项目名称列表')
    parser.add_argument('--token', '-t', required=True, help='GitLab私有访问令牌')
    
    args = parser.parse_args()
    
    # 加载项目数据
    projects_data = load_project_data()
    
    # 处理项目名称，提取真正的项目名称
    processed_projects = []
    for project_input in args.projects:
        project_name = extract_project_name(project_input)
        processed_projects.append(project_name)

    print(f"开始获取分支最新提交信息")
    print(f"分支名称: {args.branch_name}")
    print(f"目标项目: {', '.join(processed_projects)}")
    print("-" * 80)
    
    success_count = 0
    total_count = len(processed_projects)
    
    for project_name in processed_projects:
        print(f"项目: {project_name}")
        
        # 查找项目ID
        project_id = find_project_id(project_name, projects_data)
        if not project_id:
            print(f"错误: 项目 '{project_name}' 在gitrepo.json中未找到")
            continue
        
        # 获取最新提交信息
        commit_success, commit_result = get_latest_commit(project_id, args.branch_name, args.token)
        
        if commit_success:
            display_latest_commit(commit_result, args.branch_name)
            success_count += 1
        else:
            print(f"获取最新提交失败: {commit_result}")
        
        print()  # 空行分隔
    
    print("-" * 80)
    print(f"最新提交信息获取完成: {success_count}/{total_count} 个项目成功")
    
    if success_count == total_count:
        print("所有项目最新提交信息获取成功！")
    elif success_count > 0:
        print("部分项目最新提交信息获取成功")
    else:
        print("所有项目最新提交信息获取失败")

if __name__ == "__main__":
    main()