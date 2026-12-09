# EMA Hourly Continuation — HFT/USDT P26_200

**Symbol:** HFT/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 259 |
| net_profit_factor | 0.6788 |
| net_win_rate | 0.4865 |
| gross_profit_factor | 0.9451 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -2.6220 |
| sortino_ratio | -0.7994 |
| max_drawdown | 0.4153 |
| cagr | -0.3167 |
| net_avg_win | 68.6205 |
| net_avg_loss | -95.7649 |
| avg_hold_time_bars | 25.6641 |
| exposure | 0.5494 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
