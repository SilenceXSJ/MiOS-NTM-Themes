# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
"""Factor identical straight-line instructions inside one SDK program."""

from collections import defaultdict
from itertools import product


def leaves(ops, first, sdk):
    # Neither the engine prefix nor any jump, call or loop may move into a
    # subroutine. A repeated prefix can start at a branch destination, never
    # straddle it. This keeps the call stack at depth one.
    free = [
        i >= first
        and row[0]
        not in (
            sdk.NOP_STATE_STORE,
            sdk.NOP_APPROACH,
            sdk.NOP_JMP,
            sdk.NOP_CMP_SKIP,
            sdk.NOP_CALL,
            sdk.NOP_RET,
        )
        for i, row in enumerate(ops)
    ]
    for i, row in enumerate(ops):
        if row[0] == sdk.NOP_JMP:
            assert 0 < row[-1] < i
            free[row[-1] - 1 : i + 1] = [False] * (i - row[-1] + 2)
        if row[0] == sdk.NOP_CMP_SKIP and row[-1]:
            free[i + row[-1]] = False

    # Grow only prefixes shared by at least two sites. Savings include the
    # one-word CALL per site and the one-word RET at the end of the shared copy.
    hits = defaultdict(list)
    for i in range(first, len(ops) - 3):
        if all(free[i : i + 4]):
            hits[tuple(ops[i : i + 4])].append(i)
    choices = []
    for n in range(4, 129):
        more = defaultdict(list)
        for starts in hits.values():
            if len(starts) < 2:
                continue
            choices.append((len(starts) * (n - 1) - n - 1, n, starts))
            for i in starts:
                if i + n < len(ops) and free[i + n]:
                    more[tuple(ops[i : i + n + 1])].append(i)
        if not more:
            break
        hits = more

    for _, n, starts in sorted(choices, reverse=True):
        end = -1
        sites = []
        for i in starts:
            if i >= end and all(free[i : i + n]):
                sites.append(i)
                end = i + n
        if len(sites) * (n - 1) > n + 1:
            for i in sites:
                free[i : i + n] = [False] * n
            yield n, sites


def factor(builder, first, sdk):
    pid, base, count = builder.progs[-1]
    ops = builder.ops[base : base + count]
    assert ops[-1][0] == sdk.NOP_RET and not any(op[0] == sdk.NOP_CALL for op in ops)
    calls, tail = {}, []
    for n, sites in leaves(ops, first - base, sdk):
        for i in sites:
            calls[i] = n, len(tail)
        tail.extend(ops[sites[0] : sites[0] + n])
        tail.append(ops[-1])
    # Rebase relative CMP_SKIP and absolute program-local JMP independently.
    loc = {}
    pc = 0
    while pc < count:
        loc[pc] = len(loc)
        pc += calls[pc][0] if pc in calls else 1
    main = []
    for pc, pos in loc.items():
        row = ops[pc]
        if pc in calls:
            row = (sdk.NOP_CALL, 0, 0, 0, 0.0, 0.0, len(loc) + calls[pc][1])
        elif row[0] == sdk.NOP_CMP_SKIP:
            row = (*row[:-1], loc[pc + 1 + row[-1]] - pos - 1)
        elif row[0] == sdk.NOP_JMP:
            row = (*row[:-1], loc[row[-1]])
        main.append(row)
    builder.ops[base:] = main + tail
    builder.progs[-1] = (pid, base, len(main) + len(tail))
    return {base + i for i in calls}


def render_bound(code, start, loop, guards, calls, sdk, split):
    """Count original words plus two per shared occurrence (CALL and RET).

    The render section has no state writes. Equalities on the same slot
    with distinct integer constants cannot both hold. Resolve a split that
    spans several regions first, then take the largest sibling case.
    """
    assert not any(row[0] in (sdk.NOP_STATE_STORE, sdk.NOP_APPROACH) for row in code[start:])

    def price(i, end, value):
        subtotal = 0
        exclusive = defaultdict(lambda: defaultdict(int))
        while i < end:
            if i in loop:
                after, count = loop[i]
                # SET + count * (body + ADD + CMP) + (count-1) * JMP
                subtotal += count * (3 + price(i + 1, after - 3, value))
                i = after
                continue
            subtotal += 3 if i in calls else 1
            op = code[i]
            if op[0] == sdk.NOP_CMP_SKIP:
                after = i + 1 + op[-1]
                if i in guards:
                    slot, case = guards[i]
                    if slot not in value:
                        exclusive[slot][case] += price(i + 1, after, value)
                    elif value[slot] == case:
                        subtotal += price(i + 1, after, value)
                else:
                    subtotal += price(i + 1, after, value)
                i = after
            else:
                assert op[0] not in (sdk.NOP_JMP, sdk.NOP_CALL)
                i += 1
        return subtotal + sum(max(c.values()) for c in exclusive.values())

    options = [
        sorted({rhs for pos, (slot, rhs) in guards.items() if pos >= start and slot == n}) or [None]
        for n in split
    ]
    # Other values make all equality bodies for that slot empty.
    return max(
        price(start, len(code), dict(zip(split, values, strict=True))) for values in product(*options)
    )
