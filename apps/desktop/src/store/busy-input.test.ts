import { describe, expect, it } from 'vitest'

import {
  $busyInputMode,
  BUSY_DELIVERY_NOTICES,
  createDeliveryLatch,
  DEFAULT_BUSY_INPUT_MODE,
  planBusyDelivery,
  recoveredSteerText,
  resolveBusyInputMode
} from './busy-input'

describe('resolveBusyInputMode', () => {
  it('accepts every mode the runtime understands', () => {
    expect(resolveBusyInputMode('interrupt')).toBe('interrupt')
    expect(resolveBusyInputMode('queue')).toBe('queue')
    expect(resolveBusyInputMode('steer')).toBe('steer')
  })

  it('defaults to steer when the config says nothing', () => {
    // The desktop default must deliver immediately without interrupting, which
    // only `steer` does. The CLI/TUI default is `interrupt`; that value has to
    // arrive explicitly to take effect here.
    expect(DEFAULT_BUSY_INPUT_MODE).toBe('steer')
    expect(resolveBusyInputMode(undefined)).toBe('steer')
    expect(resolveBusyInputMode(null)).toBe('steer')
    expect($busyInputMode.get()).toBe('steer')
  })

  it('ignores values it does not recognise instead of guessing', () => {
    expect(resolveBusyInputMode('')).toBe('steer')
    expect(resolveBusyInputMode('interupt')).toBe('steer')
    expect(resolveBusyInputMode(42)).toBe('steer')
    expect(resolveBusyInputMode({ mode: 'steer' })).toBe('steer')
  })
})

describe('planBusyDelivery', () => {
  it('steers a plain message into the running turn', () => {
    expect(planBusyDelivery({ hasAttachments: false, hasSession: true, mode: 'steer' })).toEqual({
      action: 'steer'
    })
  })

  it('queues a steer-mode message that carries attachments', () => {
    // `session.steer` takes text only, so an attachment would be silently
    // dropped on that path.
    expect(planBusyDelivery({ hasAttachments: true, hasSession: true, mode: 'steer' })).toEqual({
      action: 'queue'
    })
  })

  it('interrupts when the user selected interrupt mode, attachments or not', () => {
    expect(planBusyDelivery({ hasAttachments: false, hasSession: true, mode: 'interrupt' })).toEqual({
      action: 'interrupt'
    })
    expect(planBusyDelivery({ hasAttachments: true, hasSession: true, mode: 'interrupt' })).toEqual({
      action: 'interrupt'
    })
  })

  it('keeps queue mode queuing', () => {
    expect(planBusyDelivery({ hasAttachments: false, hasSession: true, mode: 'queue' })).toEqual({
      action: 'queue'
    })
  })

  it('queues locally when there is no session to address', () => {
    // Nothing to steer and nothing to interrupt — the draft has to stay in the
    // composer queue until a session exists.
    for (const mode of ['interrupt', 'queue', 'steer'] as const) {
      expect(planBusyDelivery({ hasAttachments: false, hasSession: false, mode })).toEqual({
        action: 'queue'
      })
    }
  })
})

describe('createDeliveryLatch', () => {
  it('lets exactly one delivery through while it is held', () => {
    // Regression: the busy submit path used to be fire-and-forget while the
    // draft stayed in the composer, so a second Enter fired a second steer with
    // the same text and the agent read the message twice.
    const latch = createDeliveryLatch()

    expect(latch.tryAcquire()).toBe(true)
    expect(latch.tryAcquire()).toBe(false)
    expect(latch.tryAcquire()).toBe(false)
  })

  it('frees the slot once the delivery resolves', () => {
    const latch = createDeliveryLatch()

    latch.tryAcquire()
    latch.release()

    expect(latch.tryAcquire()).toBe(true)
  })

  it('ignores a redundant release', () => {
    const latch = createDeliveryLatch()

    latch.release()

    expect(latch.tryAcquire()).toBe(true)
  })

  it('keeps separate latches independent', () => {
    const first = createDeliveryLatch()
    const second = createDeliveryLatch()

    expect(first.tryAcquire()).toBe(true)
    expect(second.tryAcquire()).toBe(true)
  })
})

describe('recoveredSteerText', () => {
  it('returns the text a hard interrupt was about to discard', () => {
    expect(recoveredSteerText('also fix the tests')).toBe('also fix the tests')
  })

  it('treats a missing, blank or non-string value as nothing to restore', () => {
    for (const value of [undefined, null, '', '   \n', 42, { text: 'x' }, ['x']]) {
      expect(recoveredSteerText(value)).toBeNull()
    }
  })
})

describe('BUSY_DELIVERY_NOTICES', () => {
  it('has a distinct, non-empty acknowledgement per delivery outcome', () => {
    const notices = Object.values(BUSY_DELIVERY_NOTICES)

    expect(new Set(notices).size).toBe(notices.length)

    for (const notice of notices) {
      expect(notice.trim().length).toBeGreaterThan(0)
    }
  })
})
