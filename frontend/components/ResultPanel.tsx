'use client'

import { Sparkles, Clock } from 'lucide-react'
import { cn } from '@/lib/utils'
import FeatureItem from './FeatureItem'

interface Feature {
  name: string
  score: number
  level: 'high' | 'medium' | 'low'
}

interface ResultPanelProps {
  aiProbability: number
  confidence: 'high' | 'medium' | 'low'
  features: Feature[]
  processingTimeMs: number
  suggestion: string
}

const confidenceConfig = {
  high: { label: '高置信度', color: 'text-green-400', bg: 'bg-green-500/10', border: 'border-green-500/30' },
  medium: { label: '中置信度', color: 'text-yellow-400', bg: 'bg-yellow-500/10', border: 'border-yellow-500/30' },
  low: { label: '低置信度', color: 'text-red-400', bg: 'bg-red-500/10', border: 'border-red-500/30' },
}

export default function ResultPanel({
  aiProbability,
  confidence,
  features,
  processingTimeMs,
  suggestion,
}: ResultPanelProps) {
  const confConfig = confidenceConfig[confidence]

  return (
    <div className="w-full space-y-4">
      {/* Header */}
      <div className="flex items-center gap-2">
        <Sparkles className="w-5 h-5 text-gold" />
        <h2 className="text-lg font-semibold text-white">检测结果</h2>
      </div>

      {/* Probability Bar */}
      <div className="bg-ink-tertiary rounded p-4 border border-ink-secondary/30 space-y-3">
        <div className="flex items-center justify-between">
          <span className="text-sm text-gray-400">AI 生成概率</span>
          <span className="text-2xl font-bold text-gold">{aiProbability}%</span>
        </div>
        <div className="w-full h-3 bg-ink-secondary/40 rounded-full overflow-hidden">
          <div
            className="h-full bg-gradient-to-r from-gold-dark via-gold to-gold-light rounded-full transition-all duration-1000"
            style={{ width: `${aiProbability}%` }}
          />
        </div>
        <div className="flex items-center gap-2">
          <span
            className={cn(
              'text-xs px-2 py-1 rounded border',
              confConfig.bg,
              confConfig.border,
              confConfig.color
            )}
          >
            {confConfig.label}
          </span>
          <span className="text-xs text-gray-500 flex items-center gap-1">
            <Clock className="w-3 h-3" />
            {processingTimeMs}ms
          </span>
        </div>
      </div>

      {/* Features */}
      {features.length > 0 && (
        <div className="space-y-2">
          <h3 className="text-sm font-medium text-gray-300">检测特征</h3>
          <div className="grid gap-2">
            {features.map((feature, index) => (
              <FeatureItem
                key={index}
                name={feature.name}
                description={getFeatureDescription(feature.name)}
                level={feature.level}
                score={feature.score}
              />
            ))}
          </div>
        </div>
      )}

      {/* Suggestion */}
      <div className="bg-ink-tertiary rounded p-4 border border-gold/20">
        <h3 className="text-sm font-medium text-gold mb-2">💡 建议</h3>
        <p className="text-sm text-gray-300 leading-relaxed">{suggestion}</p>
      </div>
    </div>
  )
}

function getFeatureDescription(name: string): string {
  const descriptions: Record<string, string> = {
    '过度注释': '代码中包含过多解释性注释，可能是 AI 生成的特征',
    '模板化结构': '代码结构遵循常见模式，缺乏创意变化',
    '变量命名过于规范': '变量命名过于标准化，缺少个人风格',
    '缺乏边缘情况处理': '未考虑特殊输入或边界条件',
    '过度工程化': '使用复杂的设计模式处理简单问题',
    '生硬的中文翻译': '注释或变量名直译痕迹明显',
    '重复代码块': '存在大量重复代码片段',
  }
  return descriptions[name] || '检测到的代码特征'
}
