import forcedimension_core.dhd as dhd
import forcedimension_core.containers as containers
import time

print("=== Omega.7 测试脚本 (修正版) ===")


print("\n--- 设备连接测试 ---")
# 打开设备
device_id = dhd.open()
if device_id >= 0:
    print(f"成功连接设备! (ID: {device_id})")
    
    # 获取设备类型
    try:
        device_type = dhd.getSystemType()
        print(f"设备类型: {device_type}")
    except Exception as e:
        print(f"获取设备类型失败: {e}")
    
    print("\n--- 位置获取测试 ---")
    # 获取位置 (Vec3 仍然可用)
    pos = containers.Vec3()
    if dhd.getPosition(out=pos) >= 0:
        print(f"当前位置: x={pos.x:.4f}, y={pos.y:.4f}, z={pos.z:.4f}")
    else:
        print("获取位置失败")
    
    print("\n--- 夹爪角度测试 (新API) ---")
    # 新API：直接获取夹爪角度，不需要Double容器
    try:
        gripper_angle = dhd.getGripperAngleDeg()
        print(f"夹爪角度: {gripper_angle:.2f} 度")
    except TypeError:
        # 兼容旧API（如果新API不工作）
        print("尝试旧API方法...")
        gripper_pointer = [0.0]  # 使用列表作为输出参数
        if dhd.getGripperAngleDeg(gripper_pointer) >= 0:
            print(f"夹爪角度 (旧API): {gripper_pointer[0]:.2f} 度")
        else:
            print("两种API方法都失败了")
    except Exception as e:
        print(f"获取夹爪角度失败: {e}")
    
    print("\n--- 交互测试 ---")
    print("请移动手柄，5秒后再次读取位置...")
    time.sleep(5)
    
    # 再次获取位置
    dhd.getPosition(out=pos)
    print(f"新位置: x={pos.x:.4f}, y={pos.y:.4f}, z={pos.z:.4f}")
    
    # 再次获取夹爪角度
    try:
        new_gripper_angle = dhd.getGripperAngleDeg()
        print(f"新夹爪角度: {new_gripper_angle:.2f} 度")
    except:
        gripper_pointer = [0.0]
        dhd.getGripperAngleDeg(gripper_pointer)
        print(f"新夹爪角度 (旧API): {gripper_pointer[0]:.2f} 度")
    
    # 关闭设备
    dhd.close()
    print("\n设备已成功关闭")
else:
    error_code = dhd.getError()
    print(f"无法连接到设备 (错误代码: {error_code})")
    print("请检查：")
    print("1. 设备是否已通电并正确连接")
    print("2. udev规则是否已正确配置: /etc/udev/rules.d/40-haptic-device-udev.rules")
    print("3. 尝试运行: sudo chmod 666 /dev/haptic_device*")
    print("4. 检查设备是否被系统识别: lsusb | grep 'Force Dimension'")

print("\n=== 测试完成 ===")
