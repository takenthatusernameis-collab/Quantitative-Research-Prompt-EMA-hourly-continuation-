# EMA Hourly Continuation — ACS/USDT P8_34

**Symbol:** ACS/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 829 |
| net_profit_factor | 0.2150 |
| net_win_rate | 0.3172 |
| gross_profit_factor | 0.4712 |
| gross_win_rate | 0.3474 |
| sharpe_ratio | -15.3570 |
| sortino_ratio | -8.4504 |
| max_drawdown | 0.9974 |
| cagr | -0.9863 |
| net_avg_win | 10.3836 |
| net_avg_loss | -22.4455 |
| avg_hold_time_bars | 5.7612 |
| exposure | 0.3947 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
