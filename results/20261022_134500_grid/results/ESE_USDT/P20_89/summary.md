# EMA Hourly Continuation — ESE/USDT P20_89

**Symbol:** ESE/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 651 |
| net_profit_factor | 0.5622 |
| net_win_rate | 0.4747 |
| gross_profit_factor | 0.8393 |
| gross_win_rate | 0.4762 |
| sharpe_ratio | -4.0781 |
| sortino_ratio | -1.4631 |
| max_drawdown | 0.8378 |
| cagr | -0.5058 |
| net_avg_win | 34.4842 |
| net_avg_loss | -55.4164 |
| avg_hold_time_bars | 15.2212 |
| exposure | 0.4504 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
