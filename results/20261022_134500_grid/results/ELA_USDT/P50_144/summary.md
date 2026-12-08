# EMA Hourly Continuation — ELA/USDT P50_144

**Symbol:** ELA/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 313 |
| net_profit_factor | 0.4831 |
| net_win_rate | 0.4217 |
| gross_profit_factor | 0.7686 |
| gross_win_rate | 0.4313 |
| sharpe_ratio | -5.2911 |
| sortino_ratio | -1.7732 |
| max_drawdown | 0.6955 |
| cagr | -0.5758 |
| net_avg_win | 48.9259 |
| net_avg_loss | -73.8605 |
| avg_hold_time_bars | 12.3387 |
| exposure | 0.3218 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
