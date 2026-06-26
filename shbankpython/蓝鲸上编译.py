main.py---蓝鲸上编译
import subprocess
import sys

def print_menu(options):
    for key, value in options.items():
        print(f"{key}. {value}")

def get_user_choice(options):
    print("请选择要执行的操作")
    print_menu(options)
    while True:
        try:
            choice = int(input("请输入需要执行的操作序号: "))
            if 1 <= choice <= len(options):
                return choice
            else:
                print("输入的序号不在选项范围内，请重新输入。")
        except ValueError:
            print("请输入一个有效的数字。")



def get_module_choice():
    modules = [
        "txbk_scf_ar",                    # 新框架（蓝鲸打包）
        "txbk_scf_batch",
        "txbk_scf_bb",
        "txbk_scf_bi",
        "txbk_scf_credit",
        "txbk_scf_inner",
        "txbk_scf_loan",
        "txbk_afe_service",
        "txbk_assetpool",                # 资产池（蓝鲸打包）
        "txbk_ap_service",
        "txbk_lc_service",
        "txbk_loan_service"]

    print("请选择要构建的模块:")
    for index, module in enumerate(modules, start=1):
        print(f"{index}. {module}")
    while True:
        try:
            module_numbers = input("请输入要构建的模块序号，多个模块用空格分隔（例如: 1 3 5）: ")
            module_numbers = [int(num) for num in module_numbers.split()]
            selected_modules = [modules[num - 1] for num in module_numbers if 1 <= num <= len(modules)]
            if selected_modules:
                return selected_modules
            else:
                print("输入的序号不在模块范围内或为空，请重新输入。")
        except ValueError:
            print("请输入有效的序号。")


operations = {
    1: "交易银行【txbk】-【老框架】-【uat】发版\n",
    2: "交易银行【txbk】-【新框架】-【sit】发版\n",
    3: "交易银行【txbk】-【老框架】-【智芯环境】发版\n",
    4: "交易银行【txbk】-【新框架】-【智芯环境】发版\n",
}

# 获取用户选择
user_choice = get_user_choice(operations)

# 根据用户选择执行操作
if user_choice == 1:
    print("交易银行【txbk】-【老框架】-【uat】发版")
    print("执行操作: python create_mr.py uat txbk")
    # python create_mr.py uat txbk
    subprocess.run(["python", "create_mr.py", "uat", "txbk"])
    print("已创建mr，请在gitlab合并该mr后，在持续集成点击git-uat")

elif user_choice == 2:
    selected_modules = get_module_choice()
    for module in selected_modules:
        print("交易银行【txbk】-【新框架】-【sit】发版")
        print(f"发版模块为： {module}")
        print(f"执行操作: python txbksit.py {module}")
        # python txbksit.py  {module}
        subprocess.run(["python", "txbksit.py", module])


elif user_choice == 3:
    print("交易银行【txbk】-【老框架】-【智芯环境】发版")
    print("执行操作: python create_mr.py cbenv txbk")
    subprocess.run(["python", "create_mr.py", "cbenv", "txbk"])
    print("已创建mr，请在gitlab分别合并该mr后，在持续集成点击CB-SIT1、CB-PL1  CB-UAT1.CB-SIT2")

elif user_choice == 4:
    selected_modules = get_module_choice()
    for module in selected_modules:
        print(f"准备为模块 '{module}' 创建合并请求 (MR).")
        print(f"执行操作: python create_mr.py cbenv {module}")
        subprocess.run(["python", "create_mr.py", "cbenv_new", module])

        while True:
            print("请在GitLab合并代码，如果已完成代码合并，请输入 'y' 以继续。")
            user_input = input().strip().lower()  # 读取用户输入并转换为小写
            if user_input == 'y':
                print(f"执行操作: python txbkcbenv.py {module} CB-SIT1 CB-PL1 CB-UAT1 CB-SIT2")
                subprocess.run(["python", "txbkcbenv.py", module, "CB-SIT1", "CB-PL1", "CB-UAT1", "CB-SIT2"])
                break  # 如果用户输入 'y'，则执行操作并退出循环
            else:
                print("您尚未完成代码合并，请合并后再试。")  # 提醒用户合并代码

elif user_choice == 5:
    print("执行操作：python txbkuat.py bsmp_ac")
    subprocess.run(["python", "txbkuat.py", "bsmp_ac"])

elif user_choice == 6:
    print("执行操作：python txbkuat.py bsmp_csc")
    subprocess.run(["python", "txbkuat.py", "bsmp_csc"])
elif user_choice == 7:
    print("执行操作：python txbkuat.py bsmp_vc")
    subprocess.run(["python", "txbkuat.py", "bsmp_vc"])
else:
    # 打印其他选项的操作描述（如果需要）
    print(f"您选择执行的操作是: {operations[user_choice]}")
    sys.exit(1)