# EMA Hourly Continuation — AGI/USDT P20_89

**Symbol:** AGI/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 323 |
| net_profit_factor | 0.5407 |
| net_win_rate | 0.4303 |
| gross_profit_factor | 0.8214 |
| gross_win_rate | 0.4427 |
| sharpe_ratio | -4.5972 |
| sortino_ratio | -1.5825 |
| max_drawdown | 0.6420 |
| cagr | -0.5220 |
| net_avg_win | 53.8792 |
| net_avg_loss | -75.2757 |
| avg_hold_time_bars | 16.5851 |
| exposure | 0.4464 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
