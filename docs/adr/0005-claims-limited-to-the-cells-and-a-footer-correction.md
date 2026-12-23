<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 5. Claims limited to the cells of the grid, and the correction as a footer

- Status: accepted
- Date: 2026-12-23

## Context

The README said that the window dominates and that segmentation matters more when the window is long. The grid shows otherwise at 12 epochs: 16
segments lower the mean by less than 1 point there, against 68.5 at 6 epochs and 29.8 at 9. The erratum gave 5.1% for 16
segments stopped after 3 epochs, which is the flat network (16 segments: 3.4%), and said that more segments lower the
mean at every point of the grid, which fails at 2 and 3 epochs. The metadata named a behavioral detection that the model
does not have.

## Decision

1. The opening states two comparisons, 9 against 3 epochs and flat against 16 segments, and nothing about other windows.
   The reading of the grid says that the effect of each control depends on the value of the other, and gives the largest
   effect of splitting into 16 segments, at 6 epochs.
2. The segment-size correction leaves the list of limits and becomes a short note at the end, in the five languages.
3. The metadata says "a shorter assumed containment window". The citation note says that the archived version 1.0.0
   predates the correction.
4. The pictures give the unit (%). The generator refuses a banner text of more than two lines or a card label of more than
   three, and a test redraws every brand SVG and compares the bytes.

## Consequences

No file under the manifest changes, so `chain_hash` is the same. The archived version is not edited.
