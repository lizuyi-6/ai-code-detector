'use client'

import { Code2 } from 'lucide-react'

export default function Header() {
  return (
    <header className="w-full border-b border-ink-secondary/30 bg-ink/80 backdrop-blur-sm sticky top-0 z-50">
      <div className="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 rounded bg-gold flex items-center justify-center">
            <Code2 className="w-5 h-5 text-ink" />
          </div>
          <span className="text-lg font-semibold text-white tracking-tight">CodeCheck</span>
        </div>
        <nav className="flex items-center gap-6">
          <a href="#" className="text-sm text-gray-400 hover:text-gold transition-colors">Home</a>
          <a href="#" className="text-sm text-gray-400 hover:text-gold transition-colors">About</a>
          <a href="#" className="text-sm text-gray-400 hover:text-gold transition-colors">Docs</a>
        </nav>
      </div>
    </header>
  )
}
