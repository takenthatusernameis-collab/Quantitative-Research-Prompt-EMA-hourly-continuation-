# EMA Hourly Continuation — XRD/USDT P34_144

**Symbol:** XRD/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 244 |
| net_profit_factor | 0.5113 |
| net_win_rate | 0.4139 |
| gross_profit_factor | 0.7321 |
| gross_win_rate | 0.4262 |
| sharpe_ratio | -4.1371 |
| sortino_ratio | -1.2332 |
| max_drawdown | 0.5798 |
| cagr | -0.4408 |
| net_avg_win | 56.8721 |
| net_avg_loss | -78.5570 |
| avg_hold_time_bars | 20.0410 |
| exposure | 0.4075 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
