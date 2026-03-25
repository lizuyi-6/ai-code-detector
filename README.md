# AI Code Detector

Detect whether source code was written by AI or a human, using statistical feature analysis and ML classification.

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from detector import CodeDetector

detector = CodeDetector(use_ml=True)
result = detector.detect(code_string, language='python')

print(f"AI Probability: {result['ai_probability']}%")
print(f"Confidence: {result['confidence']}")
```

## CLI Demo

```bash
python -m detector.demo
```

## Architecture

- **Feature Extractor** (`detector/feature_extractor.py`): Extracts 12 statistical/stylistic features from code
- **Rule Engine** (`detector/rule_engine.py`): Weighted rule-based scoring
- **ML Classifier** (`detector/classifier.py`): TF-IDF + Logistic Regression
- **Code Detector** (`detector/__init__.py`): Unified interface combining all components

## Detected Features

| Feature | Description |
|---------|-------------|
| `naming_pattern_ai_score` | 0-100 score of AI-typical naming patterns |
| `error_handling_ratio` | Ratio of try/catch/throw blocks |
| `func_length_std` | Standard deviation of function lengths |
| `docstring_ratio` | Fraction of lines that are docstrings |
| `has_mixed_naming` | Whether camelCase and snake_case are mixed |
| `has_magic_numbers` | Presence of unexplained numeric literals |
| `branch_coverage` | Ratio of branch statements to total lines |

## Testing

```bash
python -m tests.test_detector
```

## 启动说明

### 方式一：一键启动（推荐）

```bash
./start.sh
```

### 方式二：手动启动

**1. 启动后端**

```bash
cd backend
pip install -r requirements.txt
python3 main.py
```

后端运行在 `http://localhost:8000`

**2. 启动前端（新开终端）**

```bash
cd frontend
npm install
npm run dev
```

前端运行在 `http://localhost:3000`

---

## API 文档

### 健康检查

```
GET /api/v1/health
```

**响应示例：**
```json
{
  "status": "ok"
}
```

### 代码检测

```
POST /api/v1/detect
Content-Type: application/json

{
  "code": "def calculate_total_sum(arr):\n    result = 0\n    for item in arr:\n        result += item\n    return result",
  "language": "python",
  "include_features": true
}
```

**响应示例：**
```json
{
  "success": true,
  "data": {
    "ai_probability": 72,
    "confidence": "high",
    "features": [
      { "name": "AI命名模式", "score": 78, "level": "high" },
      { "name": "错误处理完善度", "score": 55, "level": "medium" }
    ],
    "processing_time_ms": 12,
    "language": "python"
  }
}
```

**字段说明：**

| 字段 | 类型 | 说明 |
|------|------|------|
| `ai_probability` | int | AI生成概率 0-100 |
| `confidence` | string | 置信度：high/medium/low |
| `features` | array | 检测到的特征列表 |
| `features[].name` | string | 特征名称 |
| `features[].score` | int | 特征得分 0-100 |
| `features[].level` | string | 高/中/低 |
| `processing_time_ms` | int | 处理耗时（毫秒） |
| `language` | string | 检测到的编程语言 |

### 本地测试 API

```bash
curl -X POST http://localhost:8000/api/v1/detect \
  -H "Content-Type: application/json" \
  -d '{"code": "def calculate_total_sum(arr):\n    result = 0\n    for item in arr:\n        result += item\n    return result", "language": "python"}'
```
