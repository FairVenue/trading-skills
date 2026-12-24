# Trading skills for AI agents

**21 skills for trading research, backtesting and execution analysis.** Each skill includes a worked example and a Python script you can run offline.

Built by [FairVenue](https://fairvenue.xyz/), an AI-first trading testnet. Its API lets an agent test against an order book with virtual funds. Its proposed public fee model gives every eligible trader the same rates from the first trade, with no volume ladder.

[Explore Arena](https://fairvenue.xyz/arena) · [Read the API docs](https://fairvenue.xyz/docs) · [Build with the Agent Kit](https://github.com/FairVenue/fairvenue-agent-kit)

## Hackathon practice

Preparing an autonomous crypto trading bot for a FairVenue hackathon? Try these three checks on synthetic data. Each example runs offline with Python 3.10+ and needs no account or API key.

| Skill | Question to give your agent | Expected result |
| --- | --- | --- |
| [Trade execution](skills/trade-execution/SKILL.md) | Asks are two units at $100, two at $100.10 and four at $100.30. How many of five units can I buy at a $100.10 limit before and after the best ask disappears? | Four units at a $100.05 VWAP, then two at $100.10. |
| [Crypto trading bot](skills/crypto-trading-bot/SKILL.md) | Fill A is one unit at $100 with a $0.01 fee. Fill B is two at $100.30 with a $0.02 fee. The stream delivers A, A and B. What should I count? | Two unique fills, three units, $100.20 VWAP and $0.03 in total fees. |
| [Market making](skills/market-making/SKILL.md) | A passive buy fills at $99.98. Five seconds later the midpoint is $99.99. What remains after an illustrative 0.3 bp maker fee? | A five-second markout of $0.0070006 per unit. Realized profit depends on the exit. |

Choose all three with the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add FairVenue/trading-skills --skill trade-execution --skill crypto-trading-bot --skill market-making
```

To inspect the collection before installing, run `npx skills add FairVenue/trading-skills --list`. If you already have one of these skills, select only the others.

Check [Arena](https://fairvenue.xyz/arena?event=hackathon) for round dates and read the [rules](https://fairvenue.xyz/hackathon/rules). To practice with mock funds, reuse your Arena account and run the [Agent Kit account check](https://github.com/FairVenue/fairvenue-agent-kit/blob/main/docs/TS2_BOTS.md#first-run--no-orders). Get your operator’s approval before creating a new account or placing orders.

## Try one skill

Install the fee calculator from its own repository.

```sh
npx skills add FairVenue/trading-fee-calculator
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

Each skill has its own GitHub repository. Follow the repository link for the install command and a ready-to-use prompt. The instructions column opens the same skill in this collection.

To install a different skill, use its repository name.

```sh
npx skills add FairVenue/quantitative-research
```

### Plan and size a trade

| Repository | What your agent can do | Instructions |
| --- | --- | --- |
| [`trade-skill`](https://github.com/FairVenue/trade-skill) | Build a trade plan with a net reward-to-risk ratio. | [SKILL.md](skills/trade-skill/SKILL.md) |
| [`position-sizer`](https://github.com/FairVenue/position-sizer) | Size a position using a loss budget and lot size. | [SKILL.md](skills/position-sizer/SKILL.md) |
| [`trading-fee-calculator`](https://github.com/FairVenue/trading-fee-calculator) | Compare maker, taker and profit-linked trading fees. | [SKILL.md](skills/trading-fee-calculator/SKILL.md) |
| [`risk-metrics-calculation`](https://github.com/FairVenue/risk-metrics-calculation) | Measure drawdown, recovery and realized tail losses. | [SKILL.md](skills/risk-metrics-calculation/SKILL.md) |

### Research a strategy

| Repository | What your agent can do | Instructions |
| --- | --- | --- |
| [`quantitative-research`](https://github.com/FairVenue/quantitative-research) | Test whether a trading signal adds value after turnover. | [SKILL.md](skills/quantitative-research/SKILL.md) |
| [`backtesting-trading-strategies`](https://github.com/FairVenue/backtesting-trading-strategies) | Backtest delayed signals with explicit fill costs. | [SKILL.md](skills/backtesting-trading-strategies/SKILL.md) |
| [`trading-signal-analysis`](https://github.com/FairVenue/trading-signal-analysis) | Evaluate trading signals against a base rate and costs. | [SKILL.md](skills/trading-signal-analysis/SKILL.md) |
| [`technical-analysis`](https://github.com/FairVenue/technical-analysis) | Check a breakout against the prior range and spread. | [SKILL.md](skills/technical-analysis/SKILL.md) |
| [`stock-analysis`](https://github.com/FairVenue/stock-analysis) | Measure an earnings reaction against its benchmark. | [SKILL.md](skills/stock-analysis/SKILL.md) |

### Build and evaluate a trading bot

| Repository | What your agent can do | Instructions |
| --- | --- | --- |
| [`crypto-trading-bot`](https://github.com/FairVenue/crypto-trading-bot) | Reconcile partial fills when a trading bot reconnects. | [SKILL.md](skills/crypto-trading-bot/SKILL.md) |
| [`trade-execution`](https://github.com/FairVenue/trade-execution) | Estimate VWAP and partial fills from order book depth. | [SKILL.md](skills/trade-execution/SKILL.md) |
| [`market-making`](https://github.com/FairVenue/market-making) | Measure passive fills with markouts and inventory. | [SKILL.md](skills/market-making/SKILL.md) |
| [`funding-rate-arbitrage`](https://github.com/FairVenue/funding-rate-arbitrage) | Model spot and perpetual carry after all four fills. | [SKILL.md](skills/funding-rate-arbitrage/SKILL.md) |
| [`crypto-arbitrage-monitor`](https://github.com/FairVenue/crypto-arbitrage-monitor) | Filter cross-venue spreads by size and total cost. | [SKILL.md](skills/crypto-arbitrage-monitor/SKILL.md) |

### Replay trading decisions and reconcile results

| Repository | What your agent can do | Instructions |
| --- | --- | --- |
| [`market-data-quality`](https://github.com/FairVenue/market-data-quality) | Check order book sequence gaps, stale quotes and empty sides. | [SKILL.md](skills/market-data-quality/SKILL.md) |
| [`trading-decision-replay`](https://github.com/FairVenue/trading-decision-replay) | Reconstruct the information available to a bot when it made an order decision. | [SKILL.md](skills/trading-decision-replay/SKILL.md) |
| [`multi-agent-order-manager`](https://github.com/FairVenue/multi-agent-order-manager) | Simulate shared order limits for two trading agents. | [SKILL.md](skills/multi-agent-order-manager/SKILL.md) |
| [`trading-performance-reconciliation`](https://github.com/FairVenue/trading-performance-reconciliation) | Compare a synthetic fill ledger with leaderboard volumes and account return. | [SKILL.md](skills/trading-performance-reconciliation/SKILL.md) |
| [`prediction-market-settlement`](https://github.com/FairVenue/prediction-market-settlement) | Model binary event contract payouts, fees and void outcomes using synthetic data. | [SKILL.md](skills/prediction-market-settlement/SKILL.md) |

### Review performance

| Repository | What your agent can do | Instructions |
| --- | --- | --- |
| [`trading-journal`](https://github.com/FairVenue/trading-journal) | Attribute net trading results to setups and costs. | [SKILL.md](skills/trading-journal/SKILL.md) |
| [`portfolio-rebalancing`](https://github.com/FairVenue/portfolio-rebalancing) | Compare allocation drift with the cost of rebalancing. | [SKILL.md](skills/portfolio-rebalancing/SKILL.md) |

## From research to a testnet run

1. **Quantify the edge.** Ask `quantitative-research` to calculate the highest fee a signal can support. Replay it with `backtesting-trading-strategies` using delayed fills.
2. **Check the book.** Give `trade-execution` a timestamped depth snapshot and a price cap. Compare its effective cost with the signal's budget.
3. **Check the bot.** Replay exported fills with `crypto-trading-bot` and review net results with `trading-journal`. For a testnet run, [compare the Python SDK and local MCP server](https://fairvenue.xyz/agents#integrations).

## Replay a trading session offline

> Use `$market-data-quality` to find the first usable book after a sequence gap. With `$trading-decision-replay`, reconstruct what the bot knew when it considered replacing an order. Then use `$multi-agent-order-manager` to test two agents competing for one remaining unit.

Use `trading-performance-reconciliation` to compare a simulated fill ledger with reported maker volume, taker volume and account return. The separate `prediction-market-settlement` exercise uses a fictional binary event contract.

## Run locally

The examples use Python 3.10+ and the standard library. They run offline without API keys, wallet access or order submission.

```sh
git clone https://github.com/FairVenue/trading-skills.git
cd trading-skills
python3 skills/trading-fee-calculator/scripts/example.py
python3 skills/market-data-quality/scripts/example.py
python3 -m unittest discover -s tests
```

The workflows support research and simulation. Verify market rules and account-specific costs for any venue you study.
