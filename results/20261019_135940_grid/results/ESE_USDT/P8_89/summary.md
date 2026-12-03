# EMA Hourly Continuation — ESE/USDT P8_89

**Symbol:** ESE/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 673 |
| net_profit_factor | 0.6685 |
| net_win_rate | 0.4903 |
| gross_profit_factor | 0.9547 |
| gross_win_rate | 0.4948 |
| sharpe_ratio | -3.3546 |
| sortino_ratio | -1.2198 |
| max_drawdown | 0.8059 |
| cagr | -0.4462 |
| net_avg_win | 47.2543 |
| net_avg_loss | -68.0070 |
| avg_hold_time_bars | 21.3373 |
| exposure | 0.6527 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
