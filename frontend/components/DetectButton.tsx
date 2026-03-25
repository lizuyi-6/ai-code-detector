'use client'

import { Loader2, ScanSearch } from 'lucide-react'
import { cn } from '@/lib/utils'

interface DetectButtonProps {
  onClick: () => void
  loading: boolean
  disabled?: boolean
}

export default function DetectButton({ onClick, loading, disabled }: DetectButtonProps) {
  return (
    <button
      onClick={onClick}
      disabled={loading || disabled}
      className={cn(
        'flex items-center gap-2 px-6 py-3 rounded text-sm font-medium transition-all',
        'bg-gold text-ink hover:bg-gold-light active:scale-95',
        'disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:bg-gold disabled:active:scale-100',
        'shadow-lg shadow-gold/20 hover:shadow-gold/30'
      )}
    >
      {loading ? (
        <>
          <Loader2 className="w-4 h-4 animate-spin" />
          <span>检测中...</span>
        </>
      ) : (
        <>
          <ScanSearch className="w-4 h-4" />
          <span>开始检测</span>
        </>
      )}
    </button>
  )
}
