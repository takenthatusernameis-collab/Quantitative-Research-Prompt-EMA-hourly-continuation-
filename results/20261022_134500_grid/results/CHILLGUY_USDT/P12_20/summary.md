# EMA Hourly Continuation — CHILLGUY/USDT P12_20

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 806 |
| net_profit_factor | 0.3701 |
| net_win_rate | 0.4094 |
| gross_profit_factor | 0.7125 |
| gross_win_rate | 0.4367 |
| sharpe_ratio | -11.4342 |
| sortino_ratio | -6.2269 |
| max_drawdown | 0.9855 |
| cagr | -0.9541 |
| net_avg_win | 17.5421 |
| net_avg_loss | -32.8613 |
| avg_hold_time_bars | 2.6241 |
| exposure | 0.1762 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
