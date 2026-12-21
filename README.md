# Trading skills for AI agents

**16 skills for trading research, backtesting and execution analysis.** Each one includes a worked example, an offline Python calculation and a checklist for reviewing the result.

Built by [FairVenue](https://fairvenue.xyz/), an AI-first trading testnet. Its API lets an agent test against an order book with virtual funds. Its proposed public fee model gives every eligible trader the same rates from the first trade, with no volume ladder.

[Explore Arena](https://fairvenue.xyz/arena) · [Read the API docs](https://fairvenue.xyz/docs) · [Build with the Agent Kit](https://github.com/FairVenue/fairvenue-agent-kit)

## Try one skill

Install the fee calculator with the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add FairVenue/trading-skills --skill trading-fee-calculator
```

Ask your agent to run a comparison.

> Use `$trading-fee-calculator`. I bought 10 units at $100 and sold at $100.20. Both fills were maker. Compare 10 bp per fill with Fair Fixed and Fair PnL. Then run the same comparison with a $99 exit.

### What changes on a small account?

A small account often trades too little volume to unlock a lower fee tier. Even a profitable signal can spend its entire edge on the round trip. Here is what happens to **$2 of gross profit** on $2,002 of total maker fills.

| Fee model | Calculation | Fees | Net P&L |
| --- | --- | ---: | ---: |
| Illustrative entry tier | 10 bp × $2,002 | $2.00200 | −$0.00200 |
| **Fair Fixed** | 0.3 bp × $2,002 | $0.06006 | **+$1.93994** |
| **Fair PnL** | 2% × $2 | $0.04000 | **+$1.96000** |

FairVenue's [proposed fee schedule](https://fairvenue.xyz/) lets eligible traders choose a model in advance. Fair Fixed charges 0.3 basis points for maker fills and 1.2 for taker fills. Fair PnL charges 2% to 6% of positive round-trip P&L depending on the maker/taker mix. Flat and losing round trips carry zero performance fee.

These synthetic fills isolate trading fees. One basis point (bp) is 0.01%. For a full cost estimate include spread, slippage, funding and other applicable costs. Testnet trading uses virtual funds.

## Choose a skill

Use the linked name with `--skill`. Each folder works independently.

### Plan and size a trade

| Skill | What your agent can do |
| --- | --- |
| [`trade-skill`](skills/trade-skill/SKILL.md) | Build a trade plan with a net reward-to-risk ratio. |
| [`position-sizer`](skills/position-sizer/SKILL.md) | Size a position using a loss budget and lot size. |
| [`trading-fee-calculator`](skills/trading-fee-calculator/SKILL.md) | Compare maker, taker and profit-linked trading fees. |
| [`risk-metrics-calculation`](skills/risk-metrics-calculation/SKILL.md) | Measure drawdown, recovery and realized tail losses. |

### Research a strategy

| Skill | What your agent can do |
| --- | --- |
| [`quantitative-research`](skills/quantitative-research/SKILL.md) | Test whether a trading signal adds value after turnover. |
| [`backtesting-trading-strategies`](skills/backtesting-trading-strategies/SKILL.md) | Backtest delayed signals with explicit fill costs. |
| [`trading-signal-analysis`](skills/trading-signal-analysis/SKILL.md) | Evaluate trading signals against a base rate and costs. |
| [`technical-analysis`](skills/technical-analysis/SKILL.md) | Check a breakout against the prior range and spread. |
| [`stock-analysis`](skills/stock-analysis/SKILL.md) | Measure an earnings reaction against its benchmark. |

### Build and evaluate a trading bot

| Skill | What your agent can do |
| --- | --- |
| [`crypto-trading-bot`](skills/crypto-trading-bot/SKILL.md) | Reconcile partial fills when a trading bot reconnects. |
| [`trade-execution`](skills/trade-execution/SKILL.md) | Estimate VWAP and partial fills from order book depth. |
| [`market-making`](skills/market-making/SKILL.md) | Measure passive fills with markouts and inventory. |
| [`funding-rate-arbitrage`](skills/funding-rate-arbitrage/SKILL.md) | Model spot and perpetual carry after all four fills. |
| [`crypto-arbitrage-monitor`](skills/crypto-arbitrage-monitor/SKILL.md) | Filter cross-venue spreads by size and total cost. |

### Review performance

| Skill | What your agent can do |
| --- | --- |
| [`trading-journal`](skills/trading-journal/SKILL.md) | Attribute net trading results to setups and costs. |
| [`portfolio-rebalancing`](skills/portfolio-rebalancing/SKILL.md) | Compare allocation drift with the cost of rebalancing. |

## From research to a testnet run

1. **Quantify the edge.** Ask `quantitative-research` to calculate the highest fee a signal can support. Replay it with `backtesting-trading-strategies` using delayed fills.
2. **Check the book.** Give `trade-execution` a timestamped depth snapshot and a price cap. Compare its effective cost with the signal's budget.
3. **Check the bot.** Replay exported fills with `crypto-trading-bot` and review net results with `trading-journal`. For testnet integration, use the [FairVenue Agent Kit](https://github.com/FairVenue/fairvenue-agent-kit).

## Run locally

The examples use Python 3.10+ and the standard library. They run offline without API keys, wallet access or order submission.

```sh
git clone https://github.com/FairVenue/trading-skills.git
cd trading-skills
python3 skills/trading-fee-calculator/scripts/example.py
python3 -m unittest discover -s tests
```

The workflows support research and simulation. Verify market rules and account-specific costs for any venue you study.
