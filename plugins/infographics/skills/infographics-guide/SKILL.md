---
name: infographics-guide
description: Routes a request to the right infographics skill and sequences several skills into a workflow for charts, infographics, animated maps and data motion. Use when someone asks to make a chart or graph, turn a finding or stat into a visual, make an animated map or counter, fix a chart that looks busy or misleading, or asks which infographics skill to use first.
---

# Infographics guide

Start here for any request to turn real data into a chart, an infographic, an animated map or a data-motion clip. The seven skills in this plugin cover the honest-chart craft (CHART) and a set of map and data-motion templates. This guide decides which skill to open first and in what order.

## How to use this guide

Find the row in the table that matches the request, then follow the workflow that contains that skill. Skills in a workflow run in the order shown, except where a step says it applies only when a chart is in the clip. Each skill's own text governs its details, so read the skill before applying its rule. Stop at any step whose input is missing, and ask for it rather than guessing.

## Pick the skill

| Situation                                                                                                    | Skill                | Why                                                                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------ | -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Deciding which chart fits the message                                                                        | chart-choice         | Maps a trend to a line, a comparison to a bar, a composition to a stacked bar or donut used sparingly, and one or two numbers to a big stat or table. Defaults to bar when unsure. |
| Writing the title of a chart                                                                                 | chart-headline       | Titles state the conclusion rather than the axes, the reader should get the point in about 3 seconds, and only numbers that can be sourced appear.                                 |
| Plotting real data where the axis could mislead                                                              | honest-scales        | Bars start at zero, with no 3D, area tricks, dual axes or cherry-picked ranges. Shows the full relevant range with context and never visualises fabricated data.                   |
| A chart looks busy or cluttered                                                                              | chart-reduce         | Removes 3D, shadows, gradients and heavy gridlines, labels directly instead of using a legend, uses one colour plus one accent, and checks legibility on a phone.                  |
| About to publish a chart                                                                                     | chart-source-access  | Cites the data source and date, uses a colour-blind-safe palette without relying on colour alone, checks text contrast, and writes alt text that states the takeaway.              |
| A whole infographic from a finding or stat                                                                   | infographic-workflow | The umbrella for the CHART craft. The agent specs the visual, a design or chart tool renders it, and the human approves. Fabricated data is never used.                            |
| An animated map, route, globe zoom, self-drawing chart, counting number, versus timeline or audio visualizer | maps-and-data-motion | Eight templates with 25 presets, each with a reference file and JSON values, rendered locally with HyperFrames or Remotion.                                                        |

## Workflows

### 1. Finding to a static infographic

Order: infographic-workflow, chart-choice, chart-headline, honest-scales, chart-reduce, chart-source-access.

- Input: a real finding with its numbers, source and date.
- Hand-off: the chart form from chart-choice, then a takeaway title from chart-headline, then a zero-based scale from honest-scales, then the reduced design from chart-reduce.
- Output: a sourced, accessible spec (chart type, title, scale, direct labels, alt text) for a design or chart tool to render. The human approves it before publishing.
- Stop if the finding has no date or source. The chart cannot be published without them (chart-source-access).

### 2. Repairing a chart that misleads or looks busy

Order: honest-scales, chart-choice, chart-headline, chart-reduce, chart-source-access.

- Input: the existing chart with its data, source and date.
- Hand-off: the scale is fixed first, because the CHART framework says most charts fail at the headline or the scale. Then the chart type is checked, the title is rewritten, decoration is removed, and sourcing is added.
- Output: a corrected spec in which every original value is unchanged.
- Stop if the underlying data is unsourced or invented. Restyling does not fix that, and the fix is to get real data (honest-scales).

### 3. Animated map or data-motion clip

Order: chart-choice, honest-scales, maps-and-data-motion, chart-source-access.

- Input: the person's real numbers or places, each with its source. Use the first two steps only when the clip contains a chart.
- Hand-off: the message and chart form, then an honest scale for any bars, then a template and preset from maps-and-data-motion with its values taken from the JSON file, then credits and the source on screen.
- Output: an MP4, WebM or MOV file rendered locally, with no credits used.
- Stop if a number on screen has no source. Counters and charts must show data the person gives, with its source (maps-and-data-motion).

### 4. One number as a video beat

Order: chart-choice, maps-and-data-motion (count-up statistic), chart-source-access.

- Input: one sourced figure and its label.
- Hand-off: chart-choice confirms a big stat is the right form, then the count-up template is built with a short label and a hold on the final value.
- Output: a counting clip whose figure is sourced on screen.
- Stop if the figure is unsourced. A counter with no source fails the same gate as a chart with no source (chart-source-access, maps-and-data-motion).

## Pro habits

1. Write the takeaway as the title, not the chart's name (chart-headline).
2. Start bars at zero every time. Line charts need not, but the axis must still be honest (honest-scales, maps-and-data-motion).
3. Choose the chart from the message, and default to a bar when unsure (chart-choice).
4. Keep one chart to one message (chart-choice).
5. Label directly and use one colour plus one accent (chart-reduce).
6. Check the chart on a phone before posting (chart-reduce).
7. Cite the source and date, and write alt text that states the takeaway (chart-source-access).
8. Never let colour be the only signal, and add labels or shapes (chart-source-access).
9. Use a big stat or a table for one or two numbers instead of a chart (chart-choice).
10. In motion, let holds move only quietly, with no bouncing (maps-and-data-motion, rule 9).

## Amateur tells

1. A title that names the chart, such as "Revenue by Quarter". Fix: rewrite it as the conclusion the sourced data supports (chart-headline).
2. A bar axis cut above zero to make a small change look large. Fix: start the axis at zero and show the full relevant range (honest-scales).
3. Two y-axes on one chart. Fix: remove the dual axis and show the full range with context (honest-scales).
4. 3D effects, shadows, gradients or a legend listing many colours. Fix: remove the decoration, label the marks directly, and use one colour plus one accent (chart-reduce).
5. Red and green as the only difference between two bars. Fix: add labels or shapes (chart-source-access).
6. No source or date on the chart. Fix: cite both (chart-source-access).
7. A counter that rounds a figure into a different claim, or a number with no source. Fix: show only the figure the person gives, with its source (maps-and-data-motion, chart-headline).
8. A chart built on invented values to fill a gap. Fix: stop, and ask for the real data (honest-scales, infographic-workflow).

## When not to use this plugin

- Interactive dashboards, drill-downs or internal reporting. Those are working tools for an internal team. This plugin makes publishable visuals for an audience, so use a BI or dashboard tool for the rest.
- Interactive web maps on a website. The maps-and-data-motion skill renders video only, so use a web mapping library or skill instead.
- Generated music, voice, footage or images. maps-and-data-motion routes these to varg-ai, and infographic-workflow leaves image drawing to a design or chart tool.
- Brand identity, logos and lone quote cards with no data behind them. None of the CHART steps apply to a logo, so use a design or brand skill instead.
