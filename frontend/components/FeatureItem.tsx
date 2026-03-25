'use client'

import { AlertCircle, AlertTriangle, CheckCircle } from 'lucide-react'
import { cn } from '@/lib/utils'

interface FeatureItemProps {
  name: string
  description: string
  level: 'high' | 'medium' | 'low'
  score: number
}

const levelConfig = {
  high: {
    color: 'text-red-400',
    bg: 'bg-red-500/10',
    border: 'border-red-500/30',
    icon: AlertCircle,
  },
  medium: {
    color: 'text-yellow-400',
    bg: 'bg-yellow-500/10',
    border: 'border-yellow-500/30',
    icon: AlertTriangle,
  },
  low: {
    color: 'text-green-400',
    bg: 'bg-green-500/10',
    border: 'border-green-500/30',
    icon: CheckCircle,
  },
}

export default function FeatureItem({ name, description, level, score }: FeatureItemProps) {
  const config = levelConfig[level]
  const Icon = config.icon

  return (
    <div className={cn('flex items-start gap-3 p-3 rounded border', config.bg, config.border)}>
      <Icon className={cn('w-4 h-4 mt-0.5 shrink-0', config.color)} />
      <div className="flex-1 min-w-0">
        <div className="flex items-center justify-between gap-2">
          <span className={cn('text-sm font-medium', config.color)}>{name}</span>
          <span className="text-xs text-gray-500">{Math.round(score * 100)}%</span>
        </div>
        <p className="text-xs text-gray-400 mt-0.5">{description}</p>
      </div>
    </div>
  )
}
