import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.chrome.options import Options

# 读取JSON配置文件
with open('config.json', 'r', encoding='utf-8') as f:
    config = json.load(f)

# 设置浏览器选项
chrome_options = Options()
chrome_options.add_argument("--disable-gpu")
# chrome_options.add_argument("--headless")  # 可选，启用无头模式

# 初始化WebDriver
driver = webdriver.Chrome(options=chrome_options)

try:
    # 登录
    driver.get(config['login_info']['url'])
    
    # 定位用户名和密码输入框
    username_input = WebDriverWait(driver, 10).until(
        expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "#username"))
    )
    password_input = WebDriverWait(driver, 10).until(
        expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "#password"))
    )
    
    username_input.send_keys(config['login_info']['username'])
    password_input.send_keys(config['login_info']['password'])
    
    # 点击登录按钮
    login_button = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, "#login"))
    )
    login_button.click()
    
    # 勾选固定按钮
    fixed_check = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, config['fixed_check']['selector']))
    )
    fixed_check.click()
    
    # 导航到新增接口页面
    nav_element = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, config['add_interface']['nav_selector']))
    )
    nav_element.click()
    
    # 点击新增接口按钮
    add_button = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, config['add_interface']['add_button_selector']))
    )
    add_button.click()
    
    # 填写接口信息
    interface_name = WebDriverWait(driver, 10).until(
        expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "#interface_name"))
    )
    interface_url = WebDriverWait(driver, 10).until(
        expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "#interface_url"))
    )
    interface_desc = WebDriverWait(driver, 10).until(
        expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "#interface_desc"))
    )
    
    interface_name.send_keys(config['add_interface']['interface_info']['name'])
    interface_url.send_keys(config['add_interface']['interface_info']['url'])
    interface_desc.send_keys(config['add_interface']['interface_info']['description'])
    
    # 填写固定参数
    for key, value in config['add_interface']['interface_info']['params']['fixed'].items():
        param_input = WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_element_located((By.CSS_SELECTOR, f"#{key}"))
        )
        param_input.send_keys(value)
    
    # 处理动态参数
    for param_name, param_config in config['add_interface']['interface_info']['params']['dynamic'].items():
        selector = param_config['selector']
        value = param_config['value']
        
        if param_config['type'] == 'dropdown':
            # 处理下拉框
            dropdown = WebDriverWait(driver, 10).until(
                expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, selector))
            )
            dropdown.click()
            
            option = WebDriverWait(driver, 10).until(
                expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, f"option[value='{value}']"))
            )
            option.click()
            
        elif param_config['type'] == 'select':
            # 处理选择框
            select_element = WebDriverWait(driver, 10).until(
                expected_conditions.presence_of_element_located((By.CSS_SELECTOR, selector))
            )
            select = Select(select_element)
            select.select_by_value(value)
    
    # 提交新增接口
    submit_button = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, "#submit"))
    )
    submit_button.click()
    
    # 等待提交完成
    driver.implicitly_wait(5)
    
    # 导航到配置界面
    config_nav = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, config['configure_interface']['nav_selector']))
    )
    config_nav.click()
    
    # 选择新增的接口
    interface_select = WebDriverWait(driver, 10).until(
        expected_conditions.presence_of_element_located((By.CSS_SELECTOR, config['configure_interface']['select_interface']['selector']))
    )
    select = Select(interface_select)
    select.select_by_visible_text(config['configure_interface']['select_interface']['value'])
    
    # 填写配置参数
    for key, value in config['configure_interface']['config_
# 填写配置参数
    for key, value in config['configure_interface']['config_params']['input_params'].items():
        param_input = WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_element_located((By.CSS_SELECTOR, f"#{key}"))
        )
        param_input.send_keys(value)
    
    # 处理选择参数
    for param_name, param_config in config['configure_interface']['config_params']['select_params'].items():
        selector = param_config['selector']
        value = param_config['value']
        
        select_element = WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_element_located((By.CSS_SELECTOR, selector))
        )
        select = Select(select_element)
        select.select_by_value(value)
    
    # 提交配置
    config_submit = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, "#config-submit"))
    )
    config_submit.click()
    
    print("接口配置完成！")
    
except Exception as e:
    print(f"发生错误：{e}")
finally:
    driver.quit()