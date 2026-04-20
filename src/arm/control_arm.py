import mujoco
import mujoco.viewer
import numpy as np
import time

# 加载模型
model = mujoco.MjModel.from_xml_path("./arm/urdf/arm.xml")
data = mujoco.MjData(model)

# 打开可视化窗口
with mujoco.viewer.launch_passive(model, data) as viewer:

    start_time = time.time()

    while viewer.is_running():
        t = time.time() - start_time

        # 👉 控制6个关节（正弦运动）
        # data.ctrl[0] = 0.5 * np.sin(t)
        # data.ctrl[1] = 0.5 * np.sin(t + 1)
        # data.ctrl[2] = 0.5 * np.sin(t + 2)
        # data.ctrl[3] = 0.5 * np.sin(t + 3)
        # data.ctrl[4] = 0.5 * np.sin(t + 4)
        # data.ctrl[5] = 0.5 * np.sin(t + 5)

        data.ctrl[1] = np.pi/2
        #data.ctrl[2] = np.pi
        # data.qpos[1] = np.pi/2
        # data.qvel[1] = 0
        # data.qacc[1] = 0
        # 仿真一步
        mujoco.mj_step(model, data)

        # 同步画面
        viewer.sync()