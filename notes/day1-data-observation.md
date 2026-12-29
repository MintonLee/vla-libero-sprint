# Day 1 数据观察：lerobot/libero

- observation.state: 8 维（末端位姿 + 夹爪）
- action: 7 维（位移3 + 旋转3 + 夹爪1），归一化约 [-1,1]，夹爪 -1 为张开
- observation.images.image / image2: 双相机，各 [3,256,256]
- task: 语言指令，例 "put the white mug on the left plate..."
- total frames: 273465
- 环境：Thor + conda vla (Python 3.12)，HF 镜像 + 登录解决下载
