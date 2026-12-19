# 全脸遮挡与超大包裹观察 · 运行与复测

## HTTP 入口

| 方法 | 路径 | 代码 |
| --- | --- | --- |
| POST | `/api/bundle` | [routes](../backend/app/api/routes.py) |
| POST | `/search` | [routes](../backend/app/api/routes.py) |
| POST | `/observe` | [routes](../backend/app/api/routes.py) |
| GET | `/static/index.html` | [main](../backend/app/main.py) |
| GET | `/` | [main](../backend/app/main.py) |

[请求与断言示例](../tests/test_observation.py) · [全部测试](../tests/)

## 评测条件

先启动服务。对 4 张遮挡、4 张包裹、8 张对照图逐一验证质量标记与阈值，持续时间另由 tests/test_conditions.js 检查。

短边不足 64 像素或灰度标准差小于 9 的选区跳过评分。单帧不能证明持续停留。未接入监控帧时自动使用本仓库的演示图片。

## 部署

本地端口为 `8070`。先按 [启动指南](../README.md) 准备模型。镜像从仓库根目录构建，`docker compose -f deploy/compose.yaml up --build` 仅将端口映射到本机。镜像包含构建时放入的本地模型，请按许可管理。

在已配置模型和依赖的环境中运行 `make check`。只有轻量测试通过时，不能据此认定完整推理可用。
