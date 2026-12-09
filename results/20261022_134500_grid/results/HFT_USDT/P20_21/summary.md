# EMA Hourly Continuation — HFT/USDT P20_21

**Symbol:** HFT/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 759 |
| net_profit_factor | 0.1559 |
| net_win_rate | 0.2793 |
| gross_profit_factor | 0.5631 |
| gross_win_rate | 0.3333 |
| sharpe_ratio | -18.9138 |
| sortino_ratio | -10.4263 |
| max_drawdown | 0.9997 |
| cagr | -0.9969 |
| net_avg_win | 8.7064 |
| net_avg_loss | -21.6495 |
| avg_hold_time_bars | 1.8221 |
| exposure | 0.1143 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
