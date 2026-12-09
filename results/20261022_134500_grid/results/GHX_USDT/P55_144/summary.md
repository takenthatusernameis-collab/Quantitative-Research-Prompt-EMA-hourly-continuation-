# EMA Hourly Continuation — GHX/USDT P55_144

**Symbol:** GHX/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 329 |
| net_profit_factor | 0.2293 |
| net_win_rate | 0.3222 |
| gross_profit_factor | 0.4066 |
| gross_win_rate | 0.3313 |
| sharpe_ratio | -9.0217 |
| sortino_ratio | -3.1512 |
| max_drawdown | 0.8844 |
| cagr | -0.7922 |
| net_avg_win | 24.8003 |
| net_avg_loss | -51.4181 |
| avg_hold_time_bars | 7.8176 |
| exposure | 0.2143 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
