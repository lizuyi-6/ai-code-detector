'use client'

import { ChevronDown } from 'lucide-react'
import { cn } from '@/lib/utils'

interface LanguageSelectProps {
  value: string
  onChange: (value: string) => void
}

const languages = [
  { value: 'auto', label: '自动检测' },
  { value: 'python', label: 'Python' },
  { value: 'javascript', label: 'JavaScript' },
  { value: 'typescript', label: 'TypeScript' },
  { value: 'java', label: 'Java' },
  { value: 'go', label: 'Go' },
]

export default function LanguageSelect({ value, onChange }: LanguageSelectProps) {
  return (
    <div className="relative inline-block">
      <select
        value={value}
        onChange={(e) => onChange(e.target.value)}
        className={cn(
          'appearance-none bg-ink-tertiary border border-ink-secondary/40 text-gray-200 text-sm rounded px-4 py-2 pr-8',
          'focus:outline-none focus:border-gold/60 focus:ring-1 focus:ring-gold/30 transition-all cursor-pointer'
        )}
      >
        {languages.map((lang) => (
          <option key={lang.value} value={lang.value}>
            {lang.label}
          </option>
        ))}
      </select>
      <ChevronDown className="absolute right-2 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-500 pointer-events-none" />
    </div>
  )
}
