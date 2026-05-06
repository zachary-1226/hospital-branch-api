# 1. 选择轻量级的官方 Python 基础镜像
FROM python:3.12-slim

# 设置容器内的环境变量，防止 Python 写入 .pyc 缓存文件，以及确保控制台输出即时刷新
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 2. 全局设定工作目录为 /app
WORKDIR /app

# 安装必要的系统底层工具（若需要编译某些特定的 C 依赖，此处为标准优化实践）
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 3. 依赖文件拷贝与安装（利用 Docker 缓存层优化构建速度）
COPY requirements.txt .

# 4. 安装依赖并清理缓存以减小镜像体积
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# 5. 代码拷贝（拷贝当前目录下所有文件，包括可能存在及被依赖的 .git 文件夹）
COPY . .

# 6. 声明暴露 API 服务运行的端口（FastAPI 默认端口为 8000）
EXPOSE 8000

# 7. 启动命令：使用 uvicorn 运行服务并确保绑定到 0.0.0.0 端口 8000
CMD ["uvicorn", "app.hospital_api:app", "--host", "0.0.0.0", "--port", "8000"]
