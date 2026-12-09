# EMA Hourly Continuation — KLV/USDT P8_12

**Symbol:** KLV/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 956 |
| net_profit_factor | 0.1160 |
| net_win_rate | 0.2333 |
| gross_profit_factor | 0.4255 |
| gross_win_rate | 0.3023 |
| sharpe_ratio | -24.1403 |
| sortino_ratio | -15.5950 |
| max_drawdown | 1.0000 |
| cagr | -0.9998 |
| net_avg_win | 5.8839 |
| net_avg_loss | -15.4325 |
| avg_hold_time_bars | 2.3828 |
| exposure | 0.1898 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
