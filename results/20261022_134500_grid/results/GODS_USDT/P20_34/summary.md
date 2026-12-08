# EMA Hourly Continuation — GODS/USDT P20_34

**Symbol:** GODS/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 479 |
| net_profit_factor | 0.2999 |
| net_win_rate | 0.4384 |
| gross_profit_factor | 0.8029 |
| gross_win_rate | 0.5010 |
| sharpe_ratio | -8.5810 |
| sortino_ratio | -3.6120 |
| max_drawdown | 0.9170 |
| cagr | -0.8367 |
| net_avg_win | 18.6967 |
| net_avg_loss | -48.6655 |
| avg_hold_time_bars | 4.1712 |
| exposure | 0.1665 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
