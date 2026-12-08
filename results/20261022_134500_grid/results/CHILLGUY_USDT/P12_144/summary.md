# EMA Hourly Continuation — CHILLGUY/USDT P12_144

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.6520 |
| net_win_rate | 0.4502 |
| gross_profit_factor | 0.8249 |
| gross_win_rate | 0.4545 |
| sharpe_ratio | -2.7614 |
| sortino_ratio | -0.8043 |
| max_drawdown | 0.3995 |
| cagr | -0.3108 |
| net_avg_win | 71.9763 |
| net_avg_loss | -90.3959 |
| avg_hold_time_bars | 36.3247 |
| exposure | 0.6993 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
