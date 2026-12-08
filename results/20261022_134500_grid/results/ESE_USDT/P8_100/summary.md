# EMA Hourly Continuation — ESE/USDT P8_100

**Symbol:** ESE/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 606 |
| net_profit_factor | 0.6022 |
| net_win_rate | 0.4719 |
| gross_profit_factor | 0.8748 |
| gross_win_rate | 0.4785 |
| sharpe_ratio | -3.6697 |
| sortino_ratio | -1.2533 |
| max_drawdown | 0.8270 |
| cagr | -0.4603 |
| net_avg_win | 41.6866 |
| net_avg_loss | -61.8654 |
| avg_hold_time_bars | 25.1007 |
| exposure | 0.6914 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
