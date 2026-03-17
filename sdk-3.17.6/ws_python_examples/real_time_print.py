import forcedimension_core.dhd as dhd
import forcedimension_core.containers as containers
import time
import signal
import ctypes
import sys

def signal_handler(sig, frame):
    print("\n程序已终止，正在关闭设备...")
    dhd.close()
    sys.exit(0)

# 设置信号处理，以便在Ctrl+C时关闭
signal.signal(signal.SIGINT, signal_handler)

print("=== Omega.7 实时位置监控 ===")
print("正在连接设备...")

# 打开设备
device_id = dhd.open()
gripper_pointer = ctypes.pointer(ctypes.c_double(0.0))
if device_id >= 0:
    print(f"设备连接成功! (ID: {device_id})")
    print(f"设备类型: {dhd.getSystemType()}")
    print("\n开始实时位置监控 (按 Ctrl+C 退出)...")
    
    # 创建位置容器
    pos = containers.Vec3()
    dhd.getGripperAngleDeg(gripper_pointer)
    gripper = gripper_pointer.contents.value
    try:
        # 实时循环打印
        while True:
            # 获取位置
            if dhd.getPosition(out=pos) >= 0:
                # 格式化输出，保留4位小数
                print(f"位置: x={pos.x:.4f}, y={pos.y:.4f}, z={pos.z:.4f} (单位: mm);")
                print(f"gripper angle {gripper:.3f} deg")
            else:
                print("位置获取失败")
            
            # 每0.1秒刷新一次 (10Hz)
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n用户终止程序，正在关闭设备...")
    finally:
        dhd.close()
        print("设备已关闭，程序退出")
else:
    error_code = dhd.getError()
    print(f"设备连接失败 (错误代码: {error_code})")
    print("请检查：")
    print("1. 设备是否已通电并正确连接")
    print("2. udev规则是否已正确配置: /etc/udev/rules.d/40-haptic-device-udev.rules")
    print("3. 尝试运行: sudo chmod 666 /dev/haptic_device*")
    print("4. 检查设备是否被系统识别: lsusb | grep 'Force Dimension'")
