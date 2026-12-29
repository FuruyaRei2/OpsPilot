# OpsPilot

OpsPilot 是一个在建的智能运维实验项目。计划通过模拟电商微服务故障，验证 AI Agent 能否根据指标、日志和调用链定位故障。

## 当前进度

已实现 FastAPI 订单服务的 `GET /health` 接口。它可以验证服务能否响应 HTTP 请求，尚未检查数据库等外部依赖。故障注入、监控和 Agent 模块仍在计划中。

## 本地运行

安装 Python 3.12 和 [uv](https://docs.astral.sh/uv/) 后，在仓库根目录执行以下命令。

```bash
uv sync --locked
uv run uvicorn services.order.main:app --reload --port 8001
```

打开 [接口文档](http://127.0.0.1:8001/docs)，或在另一个终端检查服务。

```bash
curl http://127.0.0.1:8001/health
```

预期响应

```json
{"service":"order-service","status":"healthy"}
```
