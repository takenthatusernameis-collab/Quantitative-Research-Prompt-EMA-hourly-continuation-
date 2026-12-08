# EMA Hourly Continuation — C98/USDT P55_200

**Symbol:** C98/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 228 |
| net_profit_factor | 0.6904 |
| net_win_rate | 0.5044 |
| gross_profit_factor | 1.0323 |
| gross_win_rate | 0.5132 |
| sharpe_ratio | -2.1577 |
| sortino_ratio | -0.6216 |
| max_drawdown | 0.3816 |
| cagr | -0.2563 |
| net_avg_win | 64.6387 |
| net_avg_loss | -95.2852 |
| avg_hold_time_bars | 19.6842 |
| exposure | 0.3740 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
