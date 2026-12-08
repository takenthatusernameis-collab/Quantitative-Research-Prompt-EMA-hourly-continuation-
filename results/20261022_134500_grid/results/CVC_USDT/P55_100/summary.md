# EMA Hourly Continuation — CVC/USDT P55_100

**Symbol:** CVC/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 272 |
| net_profit_factor | 0.5444 |
| net_win_rate | 0.4853 |
| gross_profit_factor | 1.0208 |
| gross_win_rate | 0.5037 |
| sharpe_ratio | -4.2748 |
| sortino_ratio | -1.3560 |
| max_drawdown | 0.6040 |
| cagr | -0.4785 |
| net_avg_win | 53.4044 |
| net_avg_loss | -92.4971 |
| avg_hold_time_bars | 8.3787 |
| exposure | 0.1899 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
