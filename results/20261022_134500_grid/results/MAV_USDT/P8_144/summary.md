# EMA Hourly Continuation — MAV/USDT P8_144

**Symbol:** MAV/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 267 |
| net_profit_factor | 0.5846 |
| net_win_rate | 0.4232 |
| gross_profit_factor | 0.7753 |
| gross_win_rate | 0.4270 |
| sharpe_ratio | -3.9342 |
| sortino_ratio | -1.2166 |
| max_drawdown | 0.5514 |
| cagr | -0.4387 |
| net_avg_win | 68.4394 |
| net_avg_loss | -85.9003 |
| avg_hold_time_bars | 31.3783 |
| exposure | 0.6925 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
