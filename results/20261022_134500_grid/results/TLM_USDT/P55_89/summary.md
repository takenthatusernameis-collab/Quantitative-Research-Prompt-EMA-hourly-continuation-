# EMA Hourly Continuation — TLM/USDT P55_89

**Symbol:** TLM/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.3591 |
| net_win_rate | 0.3922 |
| gross_profit_factor | 0.7359 |
| gross_win_rate | 0.4182 |
| sharpe_ratio | -8.1862 |
| sortino_ratio | -3.1122 |
| max_drawdown | 0.8732 |
| cagr | -0.7748 |
| net_avg_win | 32.3643 |
| net_avg_loss | -58.1661 |
| avg_hold_time_bars | 4.5688 |
| exposure | 0.1454 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
