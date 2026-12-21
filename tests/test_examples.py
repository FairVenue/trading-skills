"""Numerical checks and edge cases for the standalone examples."""

import runpy
import unittest
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def load(name, func):
    return runpy.run_path(str(SKILLS / name / "scripts/example.py"))[func]


class Examples(unittest.TestCase):
    def test_catalog(self):
        readme = (ROOT / "README.md").read_text()
        for folder in SKILLS.glob("*/"):
            with self.subTest(skill=folder.name):
                doc = (folder / "SKILL.md").read_text()
                self.assertIn(f"name: {folder.name}\n", doc)
                self.assertIn(f"skills/{folder.name}/SKILL.md", readme)
                self.assertIn(
                    f"${folder.name} ", (folder / "agents/openai.yaml").read_text()
                )
                self.assertTrue((folder / "scripts/example.py").is_file())

    def test_trade(self):
        plan = load("trade-skill", "plan")
        self.assertEqual(
            plan(100, 104, 98, 10), (D("3.796"), D("2.198"), D("2.198") / D("5.994"))
        )
        self.assertIsNone(plan(100, D("100.01"), 98, 10)[2])

    def test_research(self):
        paired = load("quantitative-research", "paired")
        self.assertEqual(
            paired([12, 4, -3, 7], [2, 1, 1, 2], 2), ([8, 2, -5, 3], 2, D(10) / 3)
        )
        self.assertIsNone(paired([3], [0], 2)[2])

    def test_backtest(self):
        replay = load("backtesting-trading-strategies", "replay")
        self.assertEqual(
            replay([100, 101, 103, 102], [1, 1, 0], 10), (1, 203, D("0.797"))
        )
        self.assertEqual(replay([10, 100, 100], [1, -1], 0), (0, 300, 0))

    def test_signal(self):
        self.assertEqual(
            load("trading-signal-analysis", "expected")(60, 40, 8, 7, 3), (-1, D(2) / 3)
        )

    def test_breakout(self):
        breakout = load("technical-analysis", "breakout")
        args = ([98, 100, 99], D("100.30"), 20, D("100.40"), D("100.70"), 10)
        self.assertEqual(breakout(*args), (D("100.20"), True, D("0.0989")))
        self.assertFalse(breakout([100], D("100.20"), 20, 101, 102, 10)[1])

    def test_sizing(self):
        size = load("position-sizer", "size")
        args = (500, 10, 100, D("97.50"), 10, D("0.1"))
        self.assertEqual(size(*args), (D("3.7"), D("370.37"), D("9.98075")))
        self.assertEqual(size(*args, minimum=4), (0, 0, 0))
        self.assertEqual(size(100, 10, 100, 99, 10, 1), (0, 0, 0))

    def test_drawdown(self):
        metrics = load("risk-metrics-calculation", "metrics")
        self.assertEqual(
            metrics([100, 110, 88, 99, 111], 1), (D(".20"), 1, 2, 4, D("-.20"))
        )
        self.assertIsNone(metrics([10, 7, 8], 1)[3])

    def test_schedules(self):
        compare = load("trading-fee-calculator", "compare")
        self.assertEqual(
            compare(100, D("100.20"), 10),
            {
                "Benchmark": (D("2.002"), D("-0.002")),
                "Fair Fixed": (D("0.06006"), D("1.93994")),
                "Fair PnL": (D(".04"), D("1.96")),
            },
        )
        self.assertEqual(compare(100, 99, 10)["Fair PnL"], (0, -10))
        self.assertEqual(
            compare(100, 101, 1, "taker")["Fair PnL"], (D(".06"), D(".94"))
        )
        self.assertEqual(compare(100, 100, 1, "taker")["Fair Fixed"][0], D(".024"))

    def test_markout(self):
        mark = load("market-making", "markout")
        self.assertEqual(
            mark(1, D("99.98"), 100, D("99.99"), D(".3"))[-1], D(".0070006")
        )
        self.assertEqual(mark(-1, 103, 101, 102, 0), (2, -1, 0, 1))

    def test_depth(self):
        sweep = load("trade-execution", "sweep")
        book = [(D("100.30"), 4), (100, 2), (D("100.10"), 2)]
        self.assertEqual(
            sweep(book, 5, D("100.10"), D("1.2")),
            (4, 1, D("100.05"), D(".048024"), D("100.062006")),
        )
        self.assertEqual(sweep(book, 5, 99, 1), (0, 5, None, 0, None))

    def test_funding(self):
        carry = load("funding-rate-arbitrage", "carry")
        for rate, net in ((3, D(".3")), (-3, D("-.3"))):
            self.assertEqual(
                carry(1000, [3, 3, 3, rate], [D(".2")] * 4, D(".1"))[1:], (net, 3)
            )

    def test_spread(self):
        screen = load("crypto-arbitrage-monitor", "screen")
        self.assertEqual(
            screen(100, 3, D("100.20"), 2, 3, 5, 5, D(".15"))[-1], D(".0498")
        )
        self.assertIsNone(screen(100, 3, 101, 0, 3, 5, 5, 0)[-1])

    def test_reconnect(self):
        reconcile = load("crypto-trading-bot", "reconcile")
        a = ("A", 1, 100, D(".01"))
        b = ("B", 2, D("100.30"), D(".02"))
        self.assertEqual(reconcile(3, [b, a, a]), (2, 1, 3, 0, D("100.20"), D(".03")))
        self.assertRaises(ValueError, reconcile, 3, [a, ("A", 1, 99, 0)])
        self.assertRaises(ValueError, reconcile, 2, [a, b])

    def test_journal(self):
        summarize = load("trading-journal", "summarize")
        a = ("A", "pullback", 4, D(".30"), 2)
        b = ("B", "pullback", -1, D(".30"), 2)
        self.assertEqual(
            summarize([a, b])["pullback"][3:], (D("2.4"), D("1.2"), D(".6"))
        )
        self.assertRaises(ValueError, summarize, [a, a])

    def test_rebalance(self):
        adjust = load("portfolio-rebalancing", "rebalance")
        for a, b in [(600, 400), (400, 600)]:
            x, y, c = adjust(a, b, D(".5"), D(".05"), 10)
            self.assertEqual((a + x, b + y, c), (D("499.90"), D("499.90"), D(".20")))
        self.assertEqual(adjust(505, 495, D(".5"), D(".05"), 10), (0, 0, 0))

    def test_stock(self):
        event = load("stock-analysis", "event")
        self.assertEqual(
            event(100, 106, 200, 202, D("106.10"), D("106.60"), 5)[:3],
            (D(".06"), D(".05"), D(".39365")),
        )
