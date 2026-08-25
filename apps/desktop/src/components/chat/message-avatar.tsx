import { IconUser } from '@tabler/icons-react'
import type { FC } from 'react'

import { cn } from '@/lib/utils'

/**
 * Who is speaking, at a glance.
 *
 * The assistant gets the Elidia mark — the colourful shield, not the wordmark.
 * It is line art on transparency and reads on every skin the app ships, from
 * the warm paper light ground to the near-black dark ones, so it needs no
 * per-theme variant the way the banner does.
 *
 * Line art specifically, not the illustrated logo. Rendered at 28px the
 * illustrated version collapses into a muddy blob and elidia.png is
 * unrecognisable; the line art keeps a readable silhouette at that size, which
 * is the only size this is ever drawn at.
 *
 * The user gets a glyph rather than a picture. The desktop has no identity for
 * the person using it: no name, no email, no avatar, nothing to derive initials
 * from. A glyph is the honest representation of "you" here, and inventing a
 * face would be worse than a symbol.
 */

const MARK = 'elidia-mark.png'

const assetPath = (path: string) => `${import.meta.env.BASE_URL}${path.replace(/^\/+/, '')}`

const FRAME_CLASS =
  'grid size-7 shrink-0 place-items-center overflow-hidden rounded-full border border-(--ui-border-subtle) bg-(--ui-control-background) select-none'

export const AssistantAvatar: FC<{ className?: string }> = ({ className }) => (
  <span
    aria-hidden="true"
    className={cn(FRAME_CLASS, className)}
    data-slot="aui_assistant-avatar"
    title="Elidia Agent"
  >
    <img alt="" className="size-full object-contain p-0.5" draggable={false} src={assetPath(MARK)} />
  </span>
)

export const UserAvatar: FC<{ className?: string }> = ({ className }) => (
  <span
    aria-hidden="true"
    className={cn(FRAME_CLASS, 'text-(--ui-text-secondary)', className)}
    data-slot="aui_user-avatar"
    title="You"
  >
    <IconUser className="size-4" stroke={1.75} />
  </span>
)
