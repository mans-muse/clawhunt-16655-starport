# 验证日志 — 16655 冷启动复现（2026-12-28 10:08 CST，本机 Python 3.12.3 / Node v24.22.1）

干净目录 /tmp/cold16655（仅交付文件，无 solution_text/submit_result），按 README 复现，原始输出如下。

```
$ find . -type f | sort
./ACCEPTANCE_MATRIX.md
./CHANGELOG.md
./LICENSE-NOTICE.md
./README.md
./index.csv
./reviews/review.md
./solution/index.html
./task.md
./trajectory/trajectory.json
./verification-log.md
./verifier/verify.py
./workspace/README.md

$ python3 verifier/verify.py .
PASS solution_exists
PASS seed_20261227
PASS three_levels_12_waves
PASS four_towers
PASS economy_and_upgrade
PASS local_save
PASS index_rows_v1_scenes
PASS trajectory_aligned
PASS review_locatable
PASS license_notice
RESULT PASS 10/10
exit=0

$ python3 -c "import re,pathlib;pathlib.Path('/tmp/game16655.js').write_text(re.search(r'<script>(.*)</script>',pathlib.Path('solution/index.html').read_text(),re.S).group(1))"
$ node --check /tmp/game16655.js && echo JS_SYNTAX_OK
JS_SYNTAX_OK
exit=0

$ python3 -m http.server 8137 & curl -s -o /tmp/page16655.html -w 'HTTP %{http_code} bytes %{size_download}\n' http://127.0.0.1:8137/solution/index.html
HTTP 200 bytes 5843
<title>星港防线 v1.0</title>

$ python3 verifier/verify.py /tmp/empty16655   # 空壳样本
RESULT FAIL 0/10
exit=1

$ python3 verifier/verify.py /tmp/inc16655     # 残缺样本：删 localStorage 存档
FAIL local_save
RESULT FAIL 9/10
exit=1
```

三样本结论：空壳 FAIL 0/10、参考解 PASS 10/10、残缺 FAIL 9/10，符合黑盒判定预期。

## 截图/录屏证据可行性
- 本机无 chromium/google-chrome/playwright（which 均无、playwright 模块未装），未安装新工具，故无真实截图；不以示意图冒充。
- 可行路径：mans-muse 侧若有浏览器，在公开仓库页面打开 solution/index.html 截 S01 建造/开波/结算三帧，与 trajectory.json 三帧对齐后入仓 `screenshots/`；或我方经批准装 headless chromium 后同法补。
- 现有替代证据：trajectory.json 的 screen 字段为文本描述（720x360 HUD 等），非图像，验收强度弱于截图，标注为缺口。
