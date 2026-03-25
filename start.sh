#!/bin/bash
echo "启动 CodeCheck..."

# 启动后端
cd backend
pip install -r requirements.txt -q
python3 main.py &
BACKEND_PID=$!

# 等待后端启动
sleep 3

# 启动前端
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo "后端运行中 (PID: $BACKEND_PID)"
echo "前端运行中 (PID: $FRONTEND_PID)"
echo ""
echo "访问 http://localhost:3000 使用 CodeCheck"
echo "按 Ctrl+C 停止所有服务"

# 清理函数
cleanup() {
  kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
  echo "已停止所有服务"
  exit 0
}
trap cleanup SIGINT SIGTERM

wait
