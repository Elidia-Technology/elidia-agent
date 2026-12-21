import { cleanup, fireEvent, render, screen } from '@testing-library/react'
import type { NodeRendererProps } from 'react-arborist'
import { afterEach, describe, expect, it, vi } from 'vitest'

import { ProjectTreeRow } from './tree'
import type { TreeNode } from './use-project-tree'

afterEach(() => {
  cleanup()
})

function makeNode(data: TreeNode) {
  return {
    data,
    isOpen: false,
    isSelected: false,
    select: vi.fn(),
    toggle: vi.fn()
  }
}

function renderRow(
  data: TreeNode,
  handlers: {
    onAttachFile?: (path: string) => void
    onOpenFile?: (path: string) => void
    onPreviewFile?: (path: string) => void
  } = {}
) {
  const node = makeNode(data)

  const props = {
    dragHandle: () => undefined,
    node,
    onAttachFile: handlers.onAttachFile ?? vi.fn(),
    onAttachFolder: vi.fn(),
    onOpenFile: handlers.onOpenFile,
    onPreviewFile: handlers.onPreviewFile,
    style: {}
  } as unknown as NodeRendererProps<TreeNode> & {
    onAttachFile: (path: string) => void
    onAttachFolder: (path: string) => void
    onOpenFile?: (path: string) => void
    onPreviewFile?: (path: string) => void
  }

  render(<ProjectTreeRow {...props} />)

  return node
}

const FILE: TreeNode = { id: '/proj/src/a.ts', isDirectory: false, name: 'a.ts' }
const FOLDER: TreeNode = { id: '/proj/src', isDirectory: true, name: 'src' }

describe('ProjectTreeRow', () => {
  it('opens a file in the external editor when clicked', () => {
    const onOpenFile = vi.fn()
    const node = renderRow(FILE, { onOpenFile })

    fireEvent.click(screen.getByText('a.ts'))

    expect(onOpenFile).toHaveBeenCalledWith('/proj/src/a.ts')
    expect(node.select).toHaveBeenCalled()
  })

  it('keeps shift-click as "attach to chat" and never opens the editor', () => {
    const onOpenFile = vi.fn()
    const onAttachFile = vi.fn()

    renderRow(FILE, { onAttachFile, onOpenFile })

    fireEvent.click(screen.getByText('a.ts'), { shiftKey: true })

    expect(onAttachFile).toHaveBeenCalledWith('/proj/src/a.ts')
    expect(onOpenFile).not.toHaveBeenCalled()
  })

  it('still previews inside Elidia on double-click', () => {
    const onPreviewFile = vi.fn()

    renderRow(FILE, { onPreviewFile })

    fireEvent.doubleClick(screen.getByText('a.ts'))

    expect(onPreviewFile).toHaveBeenCalledWith('/proj/src/a.ts')
  })

  it('toggles folders instead of opening them in the editor', () => {
    const onOpenFile = vi.fn()
    const node = renderRow(FOLDER, { onOpenFile })

    fireEvent.click(screen.getByText('src'))

    expect(node.toggle).toHaveBeenCalled()
    expect(onOpenFile).not.toHaveBeenCalled()
  })

  it('does nothing for files when no editor handler is wired', () => {
    const node = renderRow(FILE, {})

    fireEvent.click(screen.getByText('a.ts'))

    expect(node.select).toHaveBeenCalled()
  })
})
