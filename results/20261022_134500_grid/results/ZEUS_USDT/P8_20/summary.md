# EMA Hourly Continuation — ZEUS/USDT P8_20

**Symbol:** ZEUS/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1164 |
| net_profit_factor | 0.4110 |
| net_win_rate | 0.3514 |
| gross_profit_factor | 0.7028 |
| gross_win_rate | 0.3651 |
| sharpe_ratio | -15.5224 |
| sortino_ratio | -10.0634 |
| max_drawdown | 0.9989 |
| cagr | -0.9933 |
| net_avg_win | 17.0417 |
| net_avg_loss | -22.4629 |
| avg_hold_time_bars | 2.7199 |
| exposure | 0.2638 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
