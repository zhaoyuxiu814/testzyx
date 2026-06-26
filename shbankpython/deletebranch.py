import requests
import sys

project_ids = {
    "txbk": 328,                           # 老框架
    "txbk_scf_ar": 783,                    # 新框架（蓝鲸打包）
    "txbk_scf_batch": 882,
    "txbk_scf_bb": 784,
    "txbk_scf_bi": 776,
    "txbk_scf_credit": 785,
    "txbk_scf_inner": 773,
    "txbk_scf_loan": 774,
    "txbk_scf_web": 779,
    "txbk_afe_service": 351,
    "txbk_ap_service": 352,
    "txbk_assetpool": 1038,                # 资产池（蓝鲸打包）
    "txbk_credit_service": 353,
    "txbk_lc_service": 488,
    "txbk_loan_service": 350,
    "txbk_workflow_service": 349,
    "bsmp_ac": 539,
    "bsmp_csc": 920,
    "bsmp_vc": 538
}

# 个人gitlab token
private_token = '你的token'


# python createbranch.py BH_TXBK_24.09.03 txbk txbk_scf_ar txbk_scf_batch txbk_scf_bb txbk_scf_bi txbk_scf_credit txbk_scf_inner txbk_scf_loan
# python createbranch.py BH_TXBK_24.05.04 txbk_assetpool txbk_ap_service

# python createbranch.py BH_TXBK_24.06.06 txbk_afe_service txbk_credit_service txbk_loan_service txbk_workflow_service
if len(sys.argv) < 3:
    print("使用方法: python 脚本名 分支名 project_name1 [project_name2 ...]")
    sys.exit(1)

# python createbranch.py BH_BSMP.VC_24.05.02 bsmp_vc
# python createbranch.py

# python createbranch.py BH_TXBK_24.05.06 txbk_scf_ar txbk_scf_batch txbk_scf_bb txbk_scf_bi txbk_scf_credit txbk_scf_inner txbk_scf_loan


# python createbranch.py TB_TXBK_24.07.01 txbk txbk_scf_ar txbk_scf_batch txbk_scf_bb  txbk_scf_credit  txbk_scf_loan
#

# 智芯版本同步
# python createbranch.py TB_TXBK_24.09.01 txbk txbk_scf_ar txbk_scf_batch txbk_scf_bb txbk_scf_credit txbk_scf_loan txbk_scf_web txbk_ap_service

branch_name = sys.argv[1]
project_names = sys.argv[2:]

for project_name in project_names:
    # 检查项目名称是否在映射字典中
    if project_name not in project_ids:
        print(f"项目名称 '{project_name}' 不存在，请检查项目名称是否正确。")
        continue



# """import requests

# url =



    project_id = project_ids[project_name]
    url = f"http://10.240.244.14/api/v4/projects/{project_id}/repository/branches/{branch_name}"


    payload={}


    headers = {
        'PRIVATE-TOKEN': private_token
    }

    try:
        response = requests.request("DELETE", url, headers=headers, json=payload)
        print(response.text)
        if response.status_code == 204:
            print(f"项目 '{project_name}''{branch_name}'分支删除成功")
            print(f"详细信息为：'{payload}'")
        else:
            print(f"项目 '{project_name}''{branch_name}' 分支删除失败. Response: {response.text}")

    except requests.exceptions.RequestException as e:
        # 打印异常信息
        print(f"请求失败: {e}")