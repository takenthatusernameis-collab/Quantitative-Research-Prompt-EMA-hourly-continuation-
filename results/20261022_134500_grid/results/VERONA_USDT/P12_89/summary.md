# EMA Hourly Continuation — VERONA/USDT P12_89

**Symbol:** VERONA/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.4161 |
| net_win_rate | 0.3890 |
| gross_profit_factor | 0.6626 |
| gross_win_rate | 0.3995 |
| sharpe_ratio | -6.9271 |
| sortino_ratio | -2.5512 |
| max_drawdown | 0.8242 |
| cagr | -0.7174 |
| net_avg_win | 39.3556 |
| net_avg_loss | -60.2255 |
| avg_hold_time_bars | 13.0235 |
| exposure | 0.4157 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
