<div align="center">
  <img src="https://github.com/user-attachments/assets/04ebaaac-3ce6-46dd-8e37-535ecd1808f8" alt="BuzzDB logo" width="340">
</div>

<p align="center">
  <strong>An educational relational database system written in C++.</strong>
</p>

BuzzDB is a modular database system designed for teaching. It introduces core database internals step by step, including storage management, indexing, query execution, transactions, recovery, concurrency control, and query optimization.

The repository is organized as a sequence of standalone C++ versions, so each file can highlight one concept.

## BuzzDB Book

The [BuzzDB Book](https://jarulraj.github.io/buzzdb-book/) is concerned with the design and implementation of relational database systems. The programs in this repository were written to illustrate the methods discussed in the book. As a rule, we introduce a new feature by modifying a program already familiar to the reader. This permits us to distinguish the difficulties peculiar to the problem under consideration from those we have already disposed of.

<a href="https://jarulraj.github.io/buzzdb-book/"><img src="https://img.shields.io/badge/Read%20Online-000000?style=for-the-badge" width="156" alt="Read Online"></a>

[Download the PDF](https://jarulraj.github.io/buzzdb-book/downloads/buzzdb-book.pdf)

## Getting Started

To compile the numbered programs, use a compiler that supports C++17. See also [C++ setup on macOS](https://medium.com/hayoung-techlog/setup-for-c-on-mac-d2056a025c85).

## Build

The [first program](001-buzzdb.cpp) contains its own data. From the repository root, compile and run it as follows:

```bash
g++ -std=c++17 -O3 -Wall -Werror -Wextra 001-buzzdb.cpp -o buzzdb
./buzzdb
```

It prints four totals: 300, 50, 500 and 500. The [second program](002-buzzdb.cpp) reads the sales from a file, so we can change the data without recompiling the program. To try it with 10,000 sales:

```bash
g++ -std=c++17 -O3 generate-data.cpp -o generate-data
./generate-data
g++ -std=c++17 -O3 -Wall -Werror -Wextra 002-buzzdb.cpp -o sales
./sales
```

Each run of [`generate-data.cpp`](generate-data.cpp) replaces `output.txt`. For other versions, substitute the source file and check the [input files](#repository-layout) below. To include debugging symbols, add `-g` to the compiler command.

On some Apple silicon setups, you may need to include `<cassert>` if your compiler reports:

```text
error: use of undeclared identifier 'assert'
```

## Core Components

| Chapter | Example | Program |
| --- | --- | --- |
| [1. The need for a database](https://jarulraj.github.io/buzzdb-book/chapters/chapter-01-what-a-dbms-does/#ch1-main-43-57) | The first program records seven sales of four products. Product 3 accounts for three of the sales, in the amounts 200, 200 and 100. For the report we want just one entry for this product, namely 500. | [`001-buzzdb.cpp`](001-buzzdb.cpp#L43-L57) |
| [2. Data representation](https://jarulraj.github.io/buzzdb-book/chapters/chapter-02-data-models-and-physical-representation/#ch2-tuple-serialize-tuple-deserializ-120-134) | A tuple need not have the same number of fields as its predecessor. We write the field count first, so that the program reading the tuple knows just how many fields to expect. | [`010-buzzdb.cpp`](010-buzzdb.cpp#L120-L134) |
| [3. Pages and files](https://jarulraj.github.io/buzzdb-book/chapters/chapter-03-storage-hierarchy-blocks-and-io/#ch3-storagemanager-load-storagemanag-332-354) | The pages in this file are numbered from 0 and contain 1,024 bytes apiece. To read page 3 we can therefore go directly to byte 3,072 without examining the preceding pages. | [`014-buzzdb.cpp`](014-buzzdb.cpp#L334-L356) |
| [4. Record layout](https://jarulraj.github.io/buzzdb-book/chapters/chapter-04-pages-records-and-file-organization/#ch4-slottedpage-166-186) | If records differ in length, the number of a record no longer tells us where it begins. We give each record a slot of fixed size and keep its position and length in the slot. | [`014-buzzdb.cpp`](014-buzzdb.cpp#L168-L172) |
| [5. Buffer management](https://jarulraj.github.io/buzzdb-book/chapters/chapter-05-buffer-management/#ch5-buffermanager-getpage-396-416) | A program may ask for the same page a hundred times. If the buffer manager retains the page after the first request, a single disk read suffices. | [`015-buzzdb.cpp`](015-buzzdb.cpp#L401-L418) |
| [6. Replacement policies](https://jarulraj.github.io/buzzdb-book/chapters/chapter-06-replacement-policies-and-working-sets/#ch6-twoqpolicy-438-483) | A scan may bring a thousand pages into memory without using any of them twice. The 2Q policy puts a new page in a FIFO queue and moves it to the LRU queue if it is used again while still there. | [`018-buzzdb.cpp`](018-buzzdb.cpp#L450-L483) |
| [7. Building an index](https://jarulraj.github.io/buzzdb-book/chapters/chapter-07-indexing-basics-and-access-paths/#ch7-hashindex-488-515) | If we want only the total sales of each product, one index entry per product will do. A second sale of product 3 increases the sum already entered under 3. | [`024-buzzdb.cpp`](024-buzzdb.cpp#L490-L504) |
| [8. Hash indexes](https://jarulraj.github.io/buzzdb-book/chapters/chapter-08-hash-indexes/#ch8-hashindex-rangequery-563-574) | Suppose we want the values for keys from 20 through 40. In this hash table the keys 119 and 20 hash to slots 19 and 20 respectively. We should miss 20 if we stopped on finding 119. | [`031-buzzdb.cpp`](031-buzzdb.cpp#L568-L576) |
| [9. B+ trees](https://jarulraj.github.io/buzzdb-book/chapters/chapter-09-bplus-trees/#ch9-bplustree-rangequery-621-647) | To find the entries from 20 through 40 in a B+ tree, we descend to the leaf where 20 belongs and follow the links between leaves. Since the keys are in order, we may stop at the first one greater than 40. | [`033-buzzdb.cpp`](033-buzzdb.cpp#L623-L649) |
| [10. Spatial indexes](https://jarulraj.github.io/buzzdb-book/chapters/chapter-10-index-cost-and-specialized-access-paths/#ch10-rtree-choosesubtree-175-203) | Suppose an R-tree node has two children. If inserting a point would enlarge one bounding rectangle by three square units and the other by five, we put the point in the first subtree. | [`z-rtree.cpp`](z-rtree.cpp#L175-L203) |
| [11. Iterators](https://jarulraj.github.io/buzzdb-book/chapters/chapter-11-iterator-model-and-operator-interfaces/#ch11-operator-589-607) | A scan and a join produce their tuples by quite different means. The program using either of them calls `next` to find out whether a tuple is available and `getOutput` to obtain it. | [`035-buzzdb.cpp`](035-buzzdb.cpp#L598-L608) |
| [12. Selection](https://jarulraj.github.io/buzzdb-book/chapters/chapter-12-selection-and-predicate-evaluation/#ch12-selectoperator-859-892) | We ask for the first sale exceeding 100. If it happens to be the seventeenth sale in the file, one call to the selection operator requires seventeen calls to the scan. | [`039-buzzdb.cpp`](039-buzzdb.cpp#L877-L894) |
| [13. Grouping and summation](https://jarulraj.github.io/buzzdb-book/chapters/chapter-13-aggregation-and-set-oriented-execution/#ch13-hashaggregationoperator-open-986-1031) | The sales of a product need not occur together in the file. A hash table lets us find the appropriate running total each time we come to another sale. | [`041-buzzdb.cpp`](041-buzzdb.cpp#L994-L1017) |
| [14. Query execution](https://jarulraj.github.io/buzzdb-book/chapters/chapter-14-from-logical-operators-to-physical-execution/#ch14-executequery-1206-1270) | Suppose we want the total sales of products 3, 4 and 5. By putting a selection between the scan and the summation, we can leave the program that adds the amounts quite unchanged. | [`044-buzzdb.cpp`](044-buzzdb.cpp#L1207-L1271) |
| [15. Column stores](https://jarulraj.github.io/buzzdb-book/chapters/chapter-15-column-stores-and-analytical-execution/#ch15-querycolumnarstorage-177-206) | We want the sum of column 3 for rows in which column 2 exceeds 80. Having found the positions of these rows in column 2, we need read only the pages of column 3 that contain them. | [`z-columnar.cpp`](z-columnar.cpp#L177-L206) |
| [16. Transactions](https://jarulraj.github.io/buzzdb-book/chapters/chapter-16-mutable-tables-and-transaction-boundaries/#ch16-txncontext-transactionmanager-1798-1824) | Suppose a clerk changes a price from 10 to 12 and then aborts the transaction. In this version, `abort` changes the status of the transaction. The price is still 12. | [`050-buzzdb.cpp`](050-buzzdb.cpp#L1805-L1824) |
| [17. Shadow paging](https://jarulraj.github.io/buzzdb-book/chapters/chapter-17-shadow-paging/#ch17-recoverymanager-pageforwrite-821-838) | A transaction may change ten records on the same page. We make a private copy of the page on the first change and use it for the other nine. | [`053-buzzdb.cpp`](053-buzzdb.cpp#L821-L838) |
| [18. Write-ahead logging](https://jarulraj.github.io/buzzdb-book/chapters/chapter-18-write-ahead-logging-log-records-lsns-and-pagelsn/#ch18-buffermanager-forcelogbeforepage-1061-1093) | The last change to a page is described by log record 40. Before writing the page to disk we must write the log through record 40, but we need not wait for record 41. | [`057-buzzdb.cpp`](057-buzzdb.cpp#L1068-L1083) |
| [19. ARIES recovery](https://jarulraj.github.io/buzzdb-book/chapters/chapter-19-aries-recovery-analysis-redo-and-undo/#ch19-recoverymanager-recover-1135-1162) | A transaction changed two pages, only one of which reached disk before the crash. In the redo pass we repeat the missing change. If the transaction had not committed, we then undo both changes. | [`061-buzzdb.cpp`](061-buzzdb.cpp#L1135-L1162) |
| [20. Checkpoints](https://jarulraj.github.io/buzzdb-book/chapters/chapter-20-checkpointing-and-restart-recovery/#ch20-recoverymanager-checkpoint-1589-1629) | A transaction begun before a checkpoint may still have to be undone. In this program we discard the earlier part of the log only when there are no active transactions and no dirty pages. | [`066-buzzdb.cpp`](066-buzzdb.cpp#L1589-L1612) |
| [21. Lock modes](https://jarulraj.github.io/buzzdb-book/chapters/chapter-21-lock-tables-and-lock-modes/#ch21-lockmanager-compatible-2963-2965) | Two transactions may hold shared locks on the same record. If one now wants an exclusive lock, it must wait until the other releases its shared lock. | [`067-buzzdb.cpp`](067-buzzdb.cpp#L2963-L2965) |
| [22. Deadlocks](https://jarulraj.github.io/buzzdb-book/chapters/chapter-22-deadlocks-and-multiple-granularity-locking/#ch22-lockmanager-acquire-2992-3017) | Suppose A is waiting for B to release a lock. If B must now wait for A, neither can proceed. The lock manager detects the cycle when B makes its request. | [`069-buzzdb.cpp`](069-buzzdb.cpp#L2992-L3017) |
| [23. Isolation levels](https://jarulraj.github.io/buzzdb-book/chapters/chapter-23-isolation-levels-and-two-phase-locking/#ch23-transactionmanager-afterstatemen-4383-4393) | Under `READ COMMITTED`, a transaction releases its read locks at the end of a `SELECT`. Another transaction may then change a record and commit, so that repeating the `SELECT` gives a different answer. | [`074-buzzdb.cpp`](074-buzzdb.cpp#L4383-L4393) |
| [24. Timestamp ordering](https://jarulraj.github.io/buzzdb-book/chapters/chapter-24-timestamp-ordering-and-optimistic-concurrency-control/#ch24-timestamporderingpolicy-4524-4587) | A transaction with timestamp 7 asks to read a record last written by a transaction with timestamp 9. This program keeps only the latest value, so it must abort the reader. | [`078-buzzdb.cpp`](078-buzzdb.cpp#L4554-L4566) |
| [25. Snapshot isolation](https://jarulraj.github.io/buzzdb-book/chapters/chapter-25-mvcc-and-snapshot-isolation/#ch25-versionmanager-visibletupleforke-4260-4283) | Suppose we keep both the version written at time 5 and the one written at time 9. A reader with a snapshot taken at time 7 can pass over the newer version and read the older one. | [`081-buzzdb.cpp`](081-buzzdb.cpp#L4260-L4283) |
| [26. Joins](https://jarulraj.github.io/buzzdb-book/chapters/chapter-26-physical-join-algorithms/#ch26-sortmergejoinoperator-3274-3330) | A customer has placed two orders and has three addresses. A join on customer number alone pairs each order with each address. We get six rows, although there were only two orders. | [`085-buzzdb.cpp`](085-buzzdb.cpp#L3300-L3330) |
| [27. Estimating costs](https://jarulraj.github.io/buzzdb-book/chapters/chapter-27-cardinality-estimation-and-cost-based-optimization/#ch27-nestedloopjoincost-hashjoincost-4718-4754) | For inputs of 10 and 100 rows, the model counts 1,000 comparisons for a nested loop and 110 hash operations for a hash join. To compare the costs we must also say what we charge for each operation. | [`090-buzzdb.cpp`](090-buzzdb.cpp#L4734-L4754) |
| [28. Join order](https://jarulraj.github.io/buzzdb-book/chapters/chapter-28-left-deep-and-bushy-join-enumeration/#ch28-queryoptimizer-choosebushyjoinor-5853-5912) | One way to join four tables is to join A to B, then add C and finally D. In a bushy plan we may instead join A to B and C to D separately, then join the two results. | [`093-buzzdb.cpp`](093-buzzdb.cpp#L5853-L5912) |
| [29. Access paths](https://jarulraj.github.io/buzzdb-book/chapters/chapter-29-access-path-selection/#ch29-queryoptimizer-chooserangeaccess-5670-5696) | An index may save considerable work in finding ten records and very little in finding all but ten. The optimizer estimates how many records satisfy the condition before deciding whether to use the index. | [`097-buzzdb.cpp`](097-buzzdb.cpp#L5670-L5696) |
| [30. The Cascades optimizer](https://jarulraj.github.io/buzzdb-book/chapters/chapter-30-cascades-optimizer/#ch30-orderpropertykey-winnerkey-4918-4934) | A plan that supplies rows in the required order may cost more than one that supplies them in no particular order. It may nevertheless cost less than the second plan followed by a sort. | [`103-buzzdb.cpp`](103-buzzdb.cpp#L4918-L4934) |
| [31. Inlining a function](https://jarulraj.github.io/buzzdb-book/chapters/chapter-31-adaptive-query-processing-and-udf-aware-optimization/#ch31-queryrewriter-4577-4616) | The function `info_type_name` looks up a name given its number. By expressing the lookup as a join, we let the optimizer consider it along with the other joins in the query. | [`105-buzzdb.cpp`](105-buzzdb.cpp#L4580-L4616) |

## Additional Projects

We have written separate programs for experiments in which most of the machinery of a database system would be superfluous.

- **Patricia tries.** Suppose we have entered `hero` in a dictionary and now enter `heron`. The place at which the first word ends is also a place from which the search for the second must continue. The two programs use [strings of letters](z-trie.cpp) and [strings of bits](z-trie-bitset.cpp) as keys.
- **Text search.** A list of the lines of [*War and Peace*](war_and_peace.txt) containing `spoke` and a similar list for `with` suffice to tell us on which lines both words occur. They do not tell us how far apart the words are. For this purpose the [inverted index](z-inverted-index.cpp) records the position of each occurrence.
- **Learned indexes.** If we knew the position of a key in a sorted array, we could dispense with the search. The [regression program](z-learned-index-regression.cpp) and the [neural network program](z-learned-index-neural.cpp) settle for an estimate and examine the entries in its neighborhood.
- **Spatial search.** We are given ten points in the plane and want those lying in a certain square. If a rectangle containing all the points of a subtree misses the square, the [R-tree program](z-rtree.cpp) disposes of the whole subtree by a single test.
- **Nearest neighbors.** Two programs are given the same 100 points in 512 dimensions and asked for the three nearest to point 66. One searches a [tree of bounding boxes](z-ndrtree.cpp). The other follows [links in a graph](z-hnsw.cpp) and checks its answer by examining all 100 points.
- **Column stores.** If a query mentions only two columns of a table, how much of the table must we read? We [count the pages read](z-columnar.cpp) with the same data arranged first by rows and then by columns.
- **Compression.** The time of a thermometer reading may require a rather large integer. The number of seconds since the preceding reading may be quite small. The [compression program](z-columnar-compression.cpp) stores these differences and packs the temperatures separately.
- **SIMD.** We want the average temperature during a specified interval. The [two loops](z-simd-simple.cpp) differ in that one tests the time of each reading separately, whereas the other tests four at a time using Arm NEON instructions.

## Repository Layout

The number in a filename identifies a version of BuzzDB, not a chapter of the book. Each version is a complete program. The names of the separate experiments begin with `z-`.

| Version | Data required |
| --- | --- |
| [001](001-buzzdb.cpp) and [018](018-buzzdb.cpp) | None need be supplied. The first program contains its seven sales and the second its sequence of page requests. |
| [002](002-buzzdb.cpp) through [017](017-buzzdb.cpp) and [023](023-buzzdb.cpp) through [046](046-buzzdb.cpp) | These programs read sales from `output.txt`. The [second build example](#build) shows how to make the file. |
| [047](047-buzzdb.cpp) through [081](081-buzzdb.cpp) | The file [`booking.txt`](booking.txt) describes one flight with eight seats. Initially no seat is held. |
| [082](082-buzzdb.cpp) through [105](105-buzzdb.cpp) | These programs read [`imdb_large.txt`](#imdb-data) when the database is empty. |

### IMDb Data

[Version 082](082-buzzdb.cpp) looks up a film by number. [Version 083](083-buzzdb.cpp) also asks for its rating. The samples [`imdb.txt`](imdb.txt) and [`imdb_medium.txt`](imdb_medium.txt) contain titles but omit the table in which the ratings are kept.

To make `imdb_large.txt`, run the [generator](make_imdb_txt.py) from the repository root:

```bash
python3 make_imdb_txt.py --mode large
```

The generator downloads the IMDb data used in the Join Order Benchmark and keeps a copy in `job_imdb_data/` for subsequent runs. It selects 10,000 films and writes the names and types of the columns of all 14 tables before writing any rows.

We can use the same input file for all 24 programs. Give each program an empty directory of its own. For example:

```bash
run=$(mktemp -d)
g++ -std=c++17 -O2 -pthread 082-buzzdb.cpp -o "$run/buzzdb"
ln -s "$PWD/imdb_large.txt" "$run/imdb_large.txt"
cd "$run"
./buzzdb
```

The first run imports the tables. A second run in the same directory uses the database already on disk, even if we have replaced `imdb_large.txt`. To try another input file, start in a new directory.

## BuzzDB Programming Assignments

The [programming assignments](https://buzzdb-docs.readthedocs.io/) have their own [setup guide](https://buzzdb-docs.readthedocs.io/part1/setup.html). We need not set up the assignments to compile the programs in this repository.

## Contributing

Please open an issue or pull request if you find a bug, have a teaching improvement, or want to extend one of the modules.

## License

BuzzDB is licensed under the [Apache-2.0 License](LICENSE).
