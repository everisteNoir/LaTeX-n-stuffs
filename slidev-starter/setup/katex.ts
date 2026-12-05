import { defineKatexSetup } from '@slidev/types'

export default defineKatexSetup(() => ({
  macros: {
    '\\R': '\\mathbb{R}', '\\C': '\\mathbb{C}', '\\N': '\\mathbb{N}', '\\Z': '\\mathbb{Z}', '\\Q': '\\mathbb{Q}',
    '\\abs': '\\lvert #1 \\rvert', '\\norm': '\\lVert #1 \\rVert',
    '\\E': '\\mathbb{E}', '\\dd': '\\mathrm{d}',
  },
}))
