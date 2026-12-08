# EMA Hourly Continuation — GHX/USDT P12_21

**Symbol:** GHX/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 735 |
| net_profit_factor | 0.1628 |
| net_win_rate | 0.2762 |
| gross_profit_factor | 0.4414 |
| gross_win_rate | 0.3238 |
| sharpe_ratio | -17.7324 |
| sortino_ratio | -9.5110 |
| max_drawdown | 0.9991 |
| cagr | -0.9940 |
| net_avg_win | 9.5703 |
| net_avg_loss | -22.4317 |
| avg_hold_time_bars | 3.2980 |
| exposure | 0.2020 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
