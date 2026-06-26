{
    "login_info": {
      "url": "http://10.240.64.245:9090/#/login",
      "username": "cfg-txbk-sit1-zj",
      "password": "@WSX3edc"
    },
    "fixed_check": {
      "selector": "固定按钮的选择器",
      "action": "click"
    },
    "add_interface": {
      "nav_selector": "导航栏选择器",
      "add_button_selector": "新增接口按钮选择器",
      "interface_info": {
        "name": "接口名称",
        "url": "接口URL",
        "description": "接口描述",
        "params": {
          "fixed": {
            "key1": "value1",
            "key2": "value2"
          },
          "dynamic": {
            "param1": {
              "type": "dropdown",
              "selector": "选择器",
              "value": "选项值"
            },
            "param2": {
              "type": "select",
              "selector": "选择器",
              "value": "选项值"
            }
          }
        }
      }
    },
    "configure_interface": {
      "nav_selector": "另一个导航栏选择器",
      "select_interface": {
        "selector": "接口选择器",
        "value": "新增接口的名称"
      },
      "config_params": {
        "input_params": {
          "key1": "value1",
          "key2": "value2"
        },
        "select_params": {
          "param1": {
            "selector": "选择器",
            "value": "选项值"
          },
          "param2": {
            "selector": "选择器",
            "value": "选项值"
          }
        }
      }
    }
  }