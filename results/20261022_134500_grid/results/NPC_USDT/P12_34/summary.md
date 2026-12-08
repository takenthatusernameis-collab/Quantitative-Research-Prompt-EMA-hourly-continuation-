# EMA Hourly Continuation — NPC/USDT P12_34

**Symbol:** NPC/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 641 |
| net_profit_factor | 0.6141 |
| net_win_rate | 0.4680 |
| gross_profit_factor | 0.9897 |
| gross_win_rate | 0.4743 |
| sharpe_ratio | -6.2036 |
| sortino_ratio | -3.0015 |
| max_drawdown | 0.8650 |
| cagr | -0.7651 |
| net_avg_win | 45.7416 |
| net_avg_loss | -65.5350 |
| avg_hold_time_bars | 4.3541 |
| exposure | 0.2326 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
