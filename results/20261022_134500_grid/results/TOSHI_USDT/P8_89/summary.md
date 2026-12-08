# EMA Hourly Continuation — TOSHI/USDT P8_89

**Symbol:** TOSHI/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 457 |
| net_profit_factor | 0.6767 |
| net_win_rate | 0.4880 |
| gross_profit_factor | 1.0245 |
| gross_win_rate | 0.4967 |
| sharpe_ratio | -3.8933 |
| sortino_ratio | -1.5875 |
| max_drawdown | 0.6889 |
| cagr | -0.5274 |
| net_avg_win | 60.5158 |
| net_avg_loss | -85.2272 |
| avg_hold_time_bars | 15.6937 |
| exposure | 0.5928 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
