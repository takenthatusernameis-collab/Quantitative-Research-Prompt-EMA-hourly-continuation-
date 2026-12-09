# EMA Hourly Continuation — HFT/USDT P55_144

**Symbol:** HFT/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.6662 |
| net_win_rate | 0.4757 |
| gross_profit_factor | 0.9547 |
| gross_win_rate | 0.4790 |
| sharpe_ratio | -3.1445 |
| sortino_ratio | -1.0561 |
| max_drawdown | 0.5190 |
| cagr | -0.3898 |
| net_avg_win | 67.1344 |
| net_avg_loss | -91.4446 |
| avg_hold_time_bars | 9.7282 |
| exposure | 0.2485 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
