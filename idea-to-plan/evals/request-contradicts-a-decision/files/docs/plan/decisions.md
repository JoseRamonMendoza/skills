# Decisions

- D1 (owner, 2026-09-14): Prices are integer cents everywhere. No floats.
- D2 (owner, 2026-10-02): Checkout offers card and bank transfer only. No deferred or
  instalment payment of any kind: legal confirmed we hold no consumer credit licence.
  Revisit only together with legal.
- D3 (owner, 2026-10-20): Orders are immutable once paid; corrections are new orders.
