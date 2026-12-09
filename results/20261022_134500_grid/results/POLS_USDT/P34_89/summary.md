# EMA Hourly Continuation — POLS/USDT P34_89

**Symbol:** POLS/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 516 |
| net_profit_factor | 0.3787 |
| net_win_rate | 0.3566 |
| gross_profit_factor | 0.7135 |
| gross_win_rate | 0.3721 |
| sharpe_ratio | -10.0000 |
| sortino_ratio | -4.3067 |
| max_drawdown | 0.9475 |
| cagr | -0.8822 |
| net_avg_win | 31.3625 |
| net_avg_loss | -45.8924 |
| avg_hold_time_bars | 6.7965 |
| exposure | 0.2923 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
