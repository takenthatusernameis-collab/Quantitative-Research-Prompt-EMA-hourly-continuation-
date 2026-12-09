# EMA Hourly Continuation — KRL/USDT P50_144

**Symbol:** KRL/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 153 |
| net_profit_factor | 0.2211 |
| net_win_rate | 0.3791 |
| gross_profit_factor | 0.7160 |
| gross_win_rate | 0.4314 |
| sharpe_ratio | -6.9586 |
| sortino_ratio | -1.6757 |
| max_drawdown | 0.7386 |
| cagr | -0.6187 |
| net_avg_win | 35.8883 |
| net_avg_loss | -99.0770 |
| avg_hold_time_bars | 22.7647 |
| exposure | 0.2903 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
