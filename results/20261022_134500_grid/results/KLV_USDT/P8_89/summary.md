# EMA Hourly Continuation — KLV/USDT P8_89

**Symbol:** KLV/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 323 |
| net_profit_factor | 0.4027 |
| net_win_rate | 0.4180 |
| gross_profit_factor | 0.6850 |
| gross_win_rate | 0.4241 |
| sharpe_ratio | -6.1185 |
| sortino_ratio | -2.0852 |
| max_drawdown | 0.7757 |
| cagr | -0.6459 |
| net_avg_win | 37.8932 |
| net_avg_loss | -67.5718 |
| avg_hold_time_bars | 25.6440 |
| exposure | 0.6903 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
