# EMA Hourly Continuation — SPA/USDT P12_144

**Symbol:** SPA/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 335 |
| net_profit_factor | 0.4133 |
| net_win_rate | 0.4030 |
| gross_profit_factor | 0.6614 |
| gross_win_rate | 0.4060 |
| sharpe_ratio | -6.2718 |
| sortino_ratio | -2.1822 |
| max_drawdown | 0.7742 |
| cagr | -0.6547 |
| net_avg_win | 40.0147 |
| net_avg_loss | -65.3580 |
| avg_hold_time_bars | 20.1224 |
| exposure | 0.5617 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
