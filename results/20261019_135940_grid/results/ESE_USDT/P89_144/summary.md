# EMA Hourly Continuation — ESE/USDT P89_144

**Symbol:** ESE/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 464 |
| net_profit_factor | 0.4539 |
| net_win_rate | 0.4246 |
| gross_profit_factor | 0.7576 |
| gross_win_rate | 0.4353 |
| sharpe_ratio | -4.9139 |
| sortino_ratio | -1.4831 |
| max_drawdown | 0.8444 |
| cagr | -0.5159 |
| net_avg_win | 35.3644 |
| net_avg_loss | -57.4892 |
| avg_hold_time_bars | 7.7565 |
| exposure | 0.1636 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
