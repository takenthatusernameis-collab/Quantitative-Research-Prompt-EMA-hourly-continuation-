# EMA Hourly Continuation — VERONA/USDT P55_200

**Symbol:** VERONA/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 189 |
| net_profit_factor | 0.6187 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.8064 |
| gross_win_rate | 0.4444 |
| sharpe_ratio | -2.7877 |
| sortino_ratio | -0.7300 |
| max_drawdown | 0.3796 |
| cagr | -0.2893 |
| net_avg_win | 72.1640 |
| net_avg_loss | -93.3159 |
| avg_hold_time_bars | 19.8201 |
| exposure | 0.3122 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
