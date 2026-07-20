# WallsParse Notes

## Potential future refactor: merge bs_lruds_at_to into bs_nlruds_at_to

`bs_lruds_at_to` (4-splay) and `bs_nlruds_at_to` (N-splay) differ in two ways:
1. `match_bs_lruds_at_to` does NOT require `-0`/`-1`/`-2`/`-3` splay naming; `match_bs_nlruds_at_to` does.
2. `bs_lruds_at_to` assigns LRUDs **positionally** (splay order → L R U D); `bs_nlruds_at_to` assigns them **geometrically** via `compute_lrud_from_splays`.

Merging them (making count=4 use `bs_nlruds_at_to`) would change LRUD output for existing data unless the positional splay order happens to agree with the geometric result. Revisit if/when the geometric approach is confirmed correct for all 4-splay cases.
