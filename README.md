# 星港防线 v1.0 — B3 可运行游戏工程（problem 16655）

3 关卡 S01-S03 共 12 波、4 类炮塔（脉冲/霜冻/轨道/新星）可升级、资源经济、本地存档，固定种子 20261227。无第三方依赖，仅需 Python 3（静态服务）与浏览器。

## 运行（3 步）
1. 在本目录执行 `python3 -m http.server 8000`
2. 浏览器打开 `http://localhost:8000/solution/index.html`
3. 选炮塔点网格建造，点已有炮塔升级，空格/按钮开波。

## 验证
`python3 verifier/verify.py .` → 真实输出 `RESULT PASS 10/10`（见 verification-log.md）。

## 结构/格式
- `solution/index.html` 游戏本体（单文件 HTML/CSS/JS）
- `index.csv` 索引，字段 version,scene,path,kind
- `trajectory/trajectory.json` 轨迹，字段 version/seed/frames[t,scene,action,screen,result]
- `reviews/review.md` 试玩评审，按 v1.0/S01-S03 定位
- `verifier/verify.py` 黑盒验证器（与参考解分离）
- `task.md` 范围说明；`workspace/README.md` 初始素材说明；`CHANGELOG.md` 版本历史
- `LICENSE-NOTICE.md` 来源与授权；`ACCEPTANCE_MATRIX.md` 验收逐条映射；`verification-log.md` 真实验证日志

可供量：本单 1 套，同结构可续供。
