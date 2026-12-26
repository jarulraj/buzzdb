<div align="center">
  <img src="https://github.com/user-attachments/assets/04ebaaac-3ce6-46dd-8e37-535ecd1808f8" alt="BuzzDB logo" width="340">
</div>

<p align="center">
  <strong>An educational relational database system written in C++.</strong>
</p>

<p align="center">
  <a href="https://buzzdb-docs.readthedocs.io/">Documentation</a>
  ·
  <a href="https://buzzdb-docs.readthedocs.io/part1/setup.html">Setup Guide</a>  ·
</p>

BuzzDB is a modular database system designed for teaching. It introduces core database internals step by step, including storage management, indexing, query execution, transactions, recovery, concurrency control, and query optimization.

The repository is organized as a sequence of standalone C++ versions, so each file can highlight one concept.

## BuzzDB Book

The [BuzzDB Book](https://jarulraj.github.io/buzzdb-book/) is concerned with the design and implementation of relational database systems. The programs in this repository were written to illustrate the methods discussed in the book. As a rule, we introduce a new feature by modifying a program already familiar to the reader. This permits us to distinguish the difficulties peculiar to the problem under consideration from those we have already disposed of.

[Read online](https://jarulraj.github.io/buzzdb-book/) · [Download the PDF](https://jarulraj.github.io/buzzdb-book/downloads/buzzdb-book.pdf)

## Getting Started

BuzzDB only requires a C++17-capable compiler.

For environment setup, see:

- [BuzzDB Linux setup guide](https://buzzdb-docs.readthedocs.io/part1/setup.html)
- [C++ setup on macOS](https://medium.com/hayoung-techlog/setup-for-c-on-mac-d2056a025c85)

## Build

Compile any standalone BuzzDB version with:

```bash
g++ -std=c++17 -O3 -Wall -Werror -Wextra <module_name>.cpp
```

For example:

```bash
g++ -std=c++17 -O3 -Wall -Werror -Wextra 104-buzzdb.cpp
./a.out
```

To include debugging symbols:

```bash
g++ -std=c++17 -O3 -Wall -Werror -Wextra -g <module_name>.cpp
```

On some Apple silicon setups, you may need to include `<cassert>` if your compiler reports:

```text
error: use of undeclared identifier 'assert'
```

## Core Components

| In the book | In the program | C++ source |
| --- | --- | --- |
| [2. Fields and tuples](https://jarulraj.github.io/buzzdb-book/chapters/chapter-02-data-models-and-physical-representation/) | A tuple is a sequence of fields. Each field carries its type. | [`007-buzzdb.cpp`](007-buzzdb.cpp#L16) |
| [3. File I/O](https://jarulraj.github.io/buzzdb-book/chapters/chapter-03-storage-hierarchy-blocks-and-io/) | Page `n` begins at byte `n * PAGE_SIZE` of the file. | [`014-buzzdb.cpp`](014-buzzdb.cpp#L334) |
| [4. Page layout](https://jarulraj.github.io/buzzdb-book/chapters/chapter-04-pages-records-and-file-organization/) | A slot gives the offset and length of a record within a page. | [`014-buzzdb.cpp`](014-buzzdb.cpp#L168) |
| [5. Buffer management](https://jarulraj.github.io/buzzdb-book/chapters/chapter-05-buffer-management/) | `getPage` reads the file only if the page is absent from the buffer. | [`015-buzzdb.cpp`](015-buzzdb.cpp#L401) |
| [6. Page replacement](https://jarulraj.github.io/buzzdb-book/chapters/chapter-06-replacement-policies-and-working-sets/) | In 2Q a second reference to a page still in the FIFO queue moves it to the LRU queue. | [`018-buzzdb.cpp`](018-buzzdb.cpp#L450) |
| [8. Hash indexes](https://jarulraj.github.io/buzzdb-book/chapters/chapter-08-hash-indexes/) | A range search examines every slot in the hash table. | [`033-buzzdb.cpp`](033-buzzdb.cpp#L568) |
| [9. B+ trees](https://jarulraj.github.io/buzzdb-book/chapters/chapter-09-bplus-trees/) | The same search descends the tree once and follows links between leaves. | [`033-buzzdb.cpp`](033-buzzdb.cpp#L623) |
| [11. Iterators](https://jarulraj.github.io/buzzdb-book/chapters/chapter-11-iterator-model-and-operator-interfaces/) | A call to `next` advances the scan by one tuple. | [`035-buzzdb.cpp`](035-buzzdb.cpp#L650) |
| [13. Aggregation](https://jarulraj.github.io/buzzdb-book/chapters/chapter-13-aggregation-and-set-oriented-execution/) | The operator keeps a separate running total for each group in a grouped sum. | [`041-buzzdb.cpp`](041-buzzdb.cpp#L938) |
| [16. Transactions](https://jarulraj.github.io/buzzdb-book/chapters/chapter-16-mutable-tables-and-transaction-boundaries/) | In this version, `abort` marks a transaction as aborted. It does not yet undo its writes. | [`050-buzzdb.cpp`](050-buzzdb.cpp#L1805) |
| [19. Recovery](https://jarulraj.github.io/buzzdb-book/chapters/chapter-19-aries-recovery-analysis-redo-and-undo/) | On restart, `recover` analyzes the log, repeats history, and undoes unfinished transactions. | [`061-buzzdb.cpp`](061-buzzdb.cpp#L1135) |
| [22. Deadlocks](https://jarulraj.github.io/buzzdb-book/chapters/chapter-22-deadlocks-and-multiple-granularity-locking/) | Before waiting for a lock, the lock manager checks whether the wait would complete a cycle. | [`071-buzzdb.cpp`](071-buzzdb.cpp#L4126) |
| [26. Joins](https://jarulraj.github.io/buzzdb-book/chapters/chapter-26-physical-join-algorithms/) | Nested loops, hashing, and sorting give three ways of computing the same equijoin. | [`085-buzzdb.cpp`](085-buzzdb.cpp#L2962) |
| [28. Join order](https://jarulraj.github.io/buzzdb-book/chapters/chapter-28-left-deep-and-bushy-join-enumeration/) | The optimizer considers plans in which both inputs to a join are themselves joins. | [`096-buzzdb.cpp`](096-buzzdb.cpp#L5434) |
| [30. Query optimization](https://jarulraj.github.io/buzzdb-book/chapters/chapter-30-cascades-optimizer/) | A memo group collects expressions that compute the same result. | [`103-buzzdb.cpp`](103-buzzdb.cpp#L4712) |

## Additional Projects

BuzzDB also includes smaller database-adjacent experiments:

- **Patricia trie** for compact lookup structures.
- **Learned indexes** using regression and neural models.
- **Columnar storage and compression** with SIMD-friendly layouts.
- **SIMD operations** for high-performance data processing experiments.
- **Spatial and vector indexes** such as R-tree, ND-tree, and HNSW examples.

## Repository Layout

- `NN-buzzdb.cpp`: self-contained teaching versions of BuzzDB.
- `z-*.cpp`: focused experiments and side projects.
- `job_imdb_data/`, `imdb*.txt`: datasets used by query execution and optimization examples.
- `refs/`: reference implementations and papers used while building optimizer versions.
- `booking.txt`: toy seat-booking workload for transactions and concurrency control.

## Contributing

Please open an issue or pull request if you find a bug, have a teaching improvement, or want to extend one of the modules.

## License

BuzzDB is licensed under the [Apache-2.0 License](LICENSE).
