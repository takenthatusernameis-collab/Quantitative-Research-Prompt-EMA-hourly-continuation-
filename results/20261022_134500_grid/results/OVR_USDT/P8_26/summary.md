# EMA Hourly Continuation — OVR/USDT P8_26

**Symbol:** OVR/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 578 |
| net_profit_factor | 0.2238 |
| net_win_rate | 0.3824 |
| gross_profit_factor | 0.5277 |
| gross_win_rate | 0.4066 |
| sharpe_ratio | -11.8073 |
| sortino_ratio | -5.4732 |
| max_drawdown | 0.9810 |
| cagr | -0.9438 |
| net_avg_win | 12.7925 |
| net_avg_loss | -35.3869 |
| avg_hold_time_bars | 6.7647 |
| exposure | 0.3258 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
