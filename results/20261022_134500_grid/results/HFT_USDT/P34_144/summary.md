# EMA Hourly Continuation — HFT/USDT P34_144

**Symbol:** HFT/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 322 |
| net_profit_factor | 0.6749 |
| net_win_rate | 0.4658 |
| gross_profit_factor | 0.9400 |
| gross_win_rate | 0.4752 |
| sharpe_ratio | -3.1486 |
| sortino_ratio | -1.0818 |
| max_drawdown | 0.5160 |
| cagr | -0.3938 |
| net_avg_win | 69.0654 |
| net_avg_loss | -89.2460 |
| avg_hold_time_bars | 14.0683 |
| exposure | 0.3744 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
