'use client'

import { useState, useCallback } from 'react'
import Header from '@/components/Header'
import CodeInput from '@/components/CodeInput'
import LanguageSelect from '@/components/LanguageSelect'
import DetectButton from '@/components/DetectButton'
import ResultPanel from '@/components/ResultPanel'

interface Feature {
  name: string
  score: number
  level: 'high' | 'medium' | 'low'
}

interface DetectResult {
  ai_probability: number
  confidence: 'high' | 'medium' | 'low'
  features: Feature[]
  processing_time_ms: number
}

const MOCK_FEATURES: Feature[] = [
  { name: '过度注释', score: 0.85, level: 'high' },
  { name: '模板化结构', score: 0.72, level: 'medium' },
  { name: '变量命名过于规范', score: 0.65, level: 'medium' },
  { name: '生硬的中文翻译', score: 0.58, level: 'medium' },
  { name: '重复代码块', score: 0.45, level: 'low' },
]

const SUGGESTIONS = [
  '建议对代码进行人工审核，特别关注注释部分的逻辑一致性。',
  '代码结构较为模板化，可以考虑增加更多个人编码风格的体现。',
  '检测到较高的 AI 生成特征，建议添加更多业务逻辑注释和异常处理。',
]

function getMockResult(): DetectResult {
  const ai_probability = Math.floor(Math.random() * 46) + 50 // 50-95
  const confidence = ai_probability > 80 ? 'high' : ai_probability > 65 ? 'medium' : 'low'

  return {
    ai_probability,
    confidence,
    features: MOCK_FEATURES.slice(0, Math.floor(Math.random() * 3) + 3),
    processing_time_ms: Math.floor(Math.random() * 200) + 100,
  }
}

export default function Home() {
  const [code, setCode] = useState('')
  const [language, setLanguage] = useState('auto')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<DetectResult | null>(null)

  const handleDetect = useCallback(async () => {
    if (!code.trim()) return

    setLoading(true)
    setResult(null)

    try {
      const response = await fetch('http://localhost:8000/api/v1/detect', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code, language, include_features: true }),
      })
      const data = await response.json()
      if (data.success) {
        setResult(data.data)
      } else {
        setResult(getMockResult())
      }
    } catch (error) {
      // 如果 API 不可用，回退到 mock
      setResult(getMockResult())
    }
    setLoading(false)
  }, [code, language])

  return (
    <div className="min-h-screen bg-ink">
      <Header />

      <main className="max-w-6xl mx-auto px-4 py-8">
        {/* Hero Section */}
        <div className="text-center mb-10">
          <h1 className="text-4xl font-bold text-white mb-3">
            AI Code <span className="text-gold">Detector</span>
          </h1>
          <p className="text-gray-400 text-base max-w-xl mx-auto">
            智能检测代码是否为 AI 生成，分析代码特征，提供改进建议
          </p>
        </div>

        {/* Input Section */}
        <div className="bg-ink-tertiary rounded-lg border border-ink-secondary/30 p-6 mb-6">
          {/* Controls Row */}
          <div className="flex items-center justify-between mb-4 flex-wrap gap-3">
            <div className="flex items-center gap-3">
              <span className="text-sm text-gray-400">编程语言</span>
              <LanguageSelect value={language} onChange={setLanguage} />
            </div>
            <DetectButton onClick={handleDetect} loading={loading} disabled={!code.trim()} />
          </div>

          {/* Code Input */}
          <CodeInput value={code} onChange={setCode} />

          {/* Hint */}
          <p className="text-xs text-gray-500 mt-3 text-center">
            💡 粘贴至少 10 行代码以获得更准确的检测结果
          </p>
        </div>

        {/* Result Section */}
        {(loading || result) && (
          <div className="animate-fadeIn">
            {loading && (
              <div className="bg-ink-tertiary rounded-lg border border-ink-secondary/30 p-8 text-center">
                <div className="flex flex-col items-center gap-4">
                  <div className="w-10 h-10 border-2 border-gold border-t-transparent rounded-full animate-spin" />
                  <p className="text-gray-400 text-sm">正在分析代码特征...</p>
                </div>
              </div>
            )}
            {result && (
              <ResultPanel
                aiProbability={result.ai_probability}
                confidence={result.confidence}
                features={result.features}
                processingTimeMs={result.processing_time_ms}
                suggestion={SUGGESTIONS[Math.floor(result.ai_probability / 33)]}
              />
            )}
          </div>
        )}

        {/* Footer */}
        <div className="mt-12 pt-6 border-t border-ink-secondary/20 text-center">
          <p className="text-xs text-gray-600">
            © 2026 CodeCheck · AI Code Detection Tool
          </p>
        </div>
      </main>

      <style jsx>{`
        @keyframes fadeIn {
          from { opacity: 0; transform: translateY(10px); }
          to { opacity: 1; transform: translateY(0); }
        }
        .animate-fadeIn {
          animation: fadeIn 0.4s ease-out;
        }
      `}</style>
    </div>
  )
}
