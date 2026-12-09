# EMA Hourly Continuation — COQ/USDT P8_50

**Symbol:** COQ/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 766 |
| net_profit_factor | 0.5035 |
| net_win_rate | 0.3786 |
| gross_profit_factor | 0.7466 |
| gross_win_rate | 0.3812 |
| sharpe_ratio | -10.0852 |
| sortino_ratio | -5.3161 |
| max_drawdown | 0.9716 |
| cagr | -0.9234 |
| net_avg_win | 33.9282 |
| net_avg_loss | -41.0561 |
| avg_hold_time_bars | 7.0770 |
| exposure | 0.4517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
