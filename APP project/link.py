# 导入依赖包
import time
from telnetlib import EC

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# 配置移动端设备信息
des_caps = {
    "platformName": "Android",
    "platformVersion": "12",
    "deviceName": "mumu",
    "appPackage": "com.tpshop.malls",
    # 这里替换成你adb查到的、能正常启动的主Activity，示例是.MainActivity
    "appActivity": ".SplashActivity",
    "appWaitActivity": "*",
    # 关键：不重置应用，避免每次强制冷启动触发权限拦截
    "noReset": True,
    # 不关闭已打开的APP
    "dontStopAppOnReset": True,
    "automationName": "UiAutomator2"
}

# 初始化设备配置信息
option = UiAutomator2Options().load_capabilities(des_caps)

# 创建驱动对象，连接本地Appium服务
driver = webdriver.Remote(
    command_executor="http://127.0.0.1:4723/wd/hub",
    options=option
)

# 获取当前页面信息
print("当前包名：", driver.current_package)
print("当前页面Activity：", driver.current_activity)
time.sleep(2)

# 滑动操作：swipe(start_x, start_y, end_x, end_y, duration)
# 对应你截图参数：起点X、起点Y、终点X、终点Y、滑动耗时ms
for i in range(3):
    driver.swipe(start_x=1000, start_y=900, end_x=500, end_y=900)
time.sleep(2)

# 2.点击我的
ele1=WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID,'com.tpshop.malls:id/mine_tv')))
ele1.click()
# 3.点击登录
ele2=WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID,"")))
# 4.输入登录信息
# 账号
# 密码
# 点击同意协议
# 点击登录
# 5.断言登录是否成功
# 定位元素：手机号
ele=WebDriverWait(driver,10).until(EC.presence_of_element_located((By.XPATH,'')))
time.sleep(3)
# 关闭驱动释放设备
driver.quit()