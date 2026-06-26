import sys
import requests

# token
private_token = '你的token'

# 从命令行获取参数
if len(sys.argv) < 3:
    print("Usage: python 脚本名 <target_branch_name> <project_name>")
    sys.exit(1)

# 源分支名称
source_branch = 'Feature_20250808'
# 目标分支
target_branch = sys.argv[1]
# 工程名称
project_names= sys.argv[2:]

project_ids = {
    "txbk": 328,
    "txbk_esb": 3250,
    "txbk_sql": 3249,                           # 老框架
    "txbk_scf_ar": 783,                    # 新框架（蓝鲸打包）
    "txbk_scf_batch": 882,
    "txbk_scf_bb": 784,
    "txbk_scf_bi": 776,
    "txbk_scf_credit": 785,
    "txbk_scf_inner": 773,
    "txbk_scf_loan": 774,
    "txbk_scf_web": 779,
    "txbk_scf_common": 781,
    "txbk_scf_workflow": 780,
    "txbk_afe_service": 351,
    "txbk_ap_service": 352,
    "txbk_assetpool": 1038,                # 资产池（蓝鲸打包）
    "txbk_credit_service": 353,
    "txbk_lc_service": 488,
    "txbk_loan_service": 350,
    "txbk_workflow_service": 349,
}


for project_name in project_names:
    # 检查项目名称是否在字典中
    if project_name not in project_ids:
        print(f"Error: Project name '{project_name}' not found in project IDs.")
        continue
    project_id = project_ids[project_name]




    url = f"http://10.240.244.14/api/v4/projects/{project_id}/merge_requests"

    headers = {
        'PRIVATE-TOKEN': private_token,
        'Content-Type': 'application/json'
    }

    payload = {
        "source_branch": source_branch,
        "target_branch": target_branch,
        "title": f"开发分支合并到月版，创建合并请求 {source_branch} 分支到 {target_branch}"
    }

    # 发送请求并获取响应
    response = requests.post(url, headers=headers, json=payload)

    # 输出响应结果
    if response.status_code == 201:
        print(f"Merge request from {source_branch} into {target_branch} - Merge request created successfully.")
    else:
        print(f"Merge request from {source_branch} into {target_branch} - Merge request creation failed. Status code: {response.status_code}")
        print(response.text)