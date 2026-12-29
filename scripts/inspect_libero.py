from lerobot.datasets.lerobot_dataset import LeRobotDataset

ds = LeRobotDataset("lerobot/libero")
frame = ds[0]
for k, v in frame.items():
    print(k, getattr(v, "shape", None))
print("task:", frame.get("task"))
print("state:", frame["observation.state"])
print("action:", frame["action"])
