# EMA Hourly Continuation — TOKEN/USDT P8_26

**Symbol:** TOKEN/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 798 |
| net_profit_factor | 0.4028 |
| net_win_rate | 0.4236 |
| gross_profit_factor | 0.7925 |
| gross_win_rate | 0.4424 |
| sharpe_ratio | -10.9030 |
| sortino_ratio | -5.8790 |
| max_drawdown | 0.9828 |
| cagr | -0.9478 |
| net_avg_win | 19.6026 |
| net_avg_loss | -35.7615 |
| avg_hold_time_bars | 4.2832 |
| exposure | 0.2848 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
