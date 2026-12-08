# EMA Hourly Continuation — CHILLGUY/USDT P8_50

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 611 |
| net_profit_factor | 0.5517 |
| net_win_rate | 0.4632 |
| gross_profit_factor | 0.8403 |
| gross_win_rate | 0.4779 |
| sharpe_ratio | -5.4825 |
| sortino_ratio | -2.5899 |
| max_drawdown | 0.8216 |
| cagr | -0.7051 |
| net_avg_win | 35.3175 |
| net_avg_loss | -55.2349 |
| avg_hold_time_bars | 9.0606 |
| exposure | 0.4613 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
