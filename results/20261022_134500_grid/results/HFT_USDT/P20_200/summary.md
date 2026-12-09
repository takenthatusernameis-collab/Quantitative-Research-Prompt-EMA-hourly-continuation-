# EMA Hourly Continuation — HFT/USDT P20_200

**Symbol:** HFT/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.6553 |
| net_win_rate | 0.4719 |
| gross_profit_factor | 0.8950 |
| gross_win_rate | 0.4762 |
| sharpe_ratio | -2.6604 |
| sortino_ratio | -0.7638 |
| max_drawdown | 0.4078 |
| cagr | -0.3064 |
| net_avg_win | 69.2041 |
| net_avg_loss | -94.3466 |
| avg_hold_time_bars | 34.4372 |
| exposure | 0.6575 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
