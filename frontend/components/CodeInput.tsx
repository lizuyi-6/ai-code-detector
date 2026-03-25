'use client'

import { cn } from '@/lib/utils'

interface CodeInputProps {
  value: string
  onChange: (value: string) => void
}

const PLACEHOLDER_CODE = `# Paste your code here for AI detection analysis
# Example:
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# This algorithm demonstrates typical AI-generated patterns:
# - Excessive comments
# - Overly verbose variable names
# - Predictable code structure
`

export default function CodeInput({ value, onChange }: CodeInputProps) {
  return (
    <div className="relative rounded overflow-hidden border border-ink-secondary/40 focus-within:border-gold/60 focus-within:ring-1 focus-within:ring-gold/30 transition-all">
      <div className="bg-ink-tertiary px-4 py-2 border-b border-ink-secondary/30 flex items-center gap-2">
        <div className="flex gap-1.5">
          <div className="w-3 h-3 rounded-full bg-red-500/80" />
          <div className="w-3 h-3 rounded-full bg-yellow-500/80" />
          <div className="w-3 h-3 rounded-full bg-green-500/80" />
        </div>
        <span className="text-xs text-gray-500 ml-2">code-input</span>
      </div>
      <textarea
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder={PLACEHOLDER_CODE}
        className={cn(
          'w-full min-h-[300px] bg-ink-tertiary text-gray-200 text-sm font-mono p-4',
          'placeholder:text-gray-600 resize-none focus:outline-none',
          'leading-relaxed'
        )}
        spellCheck={false}
      />
    </div>
  )
}
