# 08 · 全脸遮挡与超大包裹观察

对连续帧分别计算遮挡与超大包裹提示分，结合抓拍间隔、值班时段和持续时间生成复核提示。

[源码导读](#源码导读) · [系统架构](docs/ARCHITECTURE.md) · [接口与复测](docs/verification.md) · [样例数据](sample_data/) · [交付材料](deliverables/) · [模型清单](models/README.md)

![全脸遮挡与超大包裹观察演示](deliverables/08/08-1.png)

## 源码导读

| 环节 | 实现 |
| --- | --- |
| 选区与解码 | [`backend/app/infrastructure/images.py`](backend/app/infrastructure/images.py) |
| 模型编码 | [`backend/app/infrastructure/clip_runtime.py`](backend/app/infrastructure/clip_runtime.py) |
| 局部特征 | [`backend/app/algorithms/color_histogram.py`](backend/app/algorithms/color_histogram.py) |
| 对照评分 | [`backend/app/services/observation.py`](backend/app/services/observation.py) |
| 前端交互 | [`frontend/src/views/observation.js`](frontend/src/views/observation.js) |
| 回归测试 | [`tests/test_observation.py`](tests/test_observation.py) |

[后端入口](backend/app/main.py) 负责组装 FastAPI 服务。浏览器从 [前端入口](frontend/src/main.js) 加载交互逻辑，沿用 `/static` 资源地址，无需额外启动前端服务器。

短边不足 64 像素或灰度标准差小于 9 的选区跳过评分。单帧不能证明持续停留。未接入监控帧时自动使用本仓库的演示图片。

## 本地运行

建议使用 Python 3.12 和 Node.js 22。请在仓库根目录运行命令。模型权重未随 Git 源码分发，放在 `models/` 下。联网准备机可用 `bash scripts/download_models.sh` 获取并校验 `ViT-B-16.pt`。

```bash
make install
make dev
```

打开 [本地页面](http://127.0.0.1:8070/)。环境已就绪时可直接 `bash start.sh`。端口可通过 `PORT` 修改。

## 验证

- `make lint` 检查 Python 与 JavaScript 语法。
- `make test` 执行测试。[GitHub Actions](.github/workflows/ci.yml) 只运行无需模型的检查。
- `make benchmark` 复测本题。先启动服务。对 4 张遮挡、4 张包裹、8 张对照图逐一验证质量标记与阈值，持续时间另由 tests/test_conditions.js 检查。

详见 [接口、评测条件与部署](docs/verification.md) 和 [开源许可](LICENSE)。

## 演示与兼容性

[五分钟演示](deliverables/08/demo.md) · [一页说明](deliverables/08/summary.pdf)

本仓库默认打开 #08，可单独启动。原导航 `/?7` 至 `/?10` 保留。其他页面按需从 [前端兼容目录](frontend/src/compat/) 加载，对应接口见 [后端兼容目录](backend/app/compat/)。外部帧库可选，独立试运行使用 `sample_data/` 下的静态样图。

[历史联测记录](evaluation/reports/) 包含多题数据。本题的复测口径见上文。样例结果不代表真实街区的准确率。
