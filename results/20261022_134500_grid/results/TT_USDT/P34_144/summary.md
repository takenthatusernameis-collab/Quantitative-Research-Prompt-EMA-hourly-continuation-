# EMA Hourly Continuation — TT/USDT P34_144

**Symbol:** TT/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 715 |
| net_profit_factor | 0.3807 |
| net_win_rate | 0.3301 |
| gross_profit_factor | 0.6035 |
| gross_win_rate | 0.3399 |
| sharpe_ratio | -8.6561 |
| sortino_ratio | -3.2521 |
| max_drawdown | 0.9816 |
| cagr | -0.7897 |
| net_avg_win | 25.5335 |
| net_avg_loss | -33.0484 |
| avg_hold_time_bars | 13.4210 |
| exposure | 0.4342 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
