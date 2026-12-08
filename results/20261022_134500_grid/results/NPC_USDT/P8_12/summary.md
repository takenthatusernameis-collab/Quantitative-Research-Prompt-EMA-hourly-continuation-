# EMA Hourly Continuation — NPC/USDT P8_12

**Symbol:** NPC/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 919 |
| net_profit_factor | 0.3159 |
| net_win_rate | 0.3841 |
| gross_profit_factor | 0.7831 |
| gross_win_rate | 0.4124 |
| sharpe_ratio | -15.3866 |
| sortino_ratio | -9.0194 |
| max_drawdown | 0.9986 |
| cagr | -0.9917 |
| net_avg_win | 13.0648 |
| net_avg_loss | -25.7911 |
| avg_hold_time_bars | 1.9478 |
| exposure | 0.1492 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
