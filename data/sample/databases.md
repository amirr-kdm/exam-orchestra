Relational model. A relation is a table with rows (tuples) and columns (attributes). Each relation has a schema that names its attributes and their domains.

Keys. A superkey is a set of attributes that uniquely identifies a tuple. A candidate key is a minimal superkey. The primary key is the candidate key chosen by the designer. A foreign key references the primary key of another relation and enforces referential integrity.

Functional dependencies. X -> Y holds if any two tuples that agree on X also agree on Y. Armstrong's axioms (reflexivity, augmentation, transitivity) are sound and complete for inferring functional dependencies.

Normalization. 1NF requires atomic attribute values. 2NF removes partial dependencies of non-key attributes on part of a composite key. 3NF removes transitive dependencies. BCNF requires that for every non-trivial dependency X -> Y, X is a superkey. Every BCNF relation is in 3NF, but not every 3NF relation is in BCNF.

Transactions. A transaction is a unit of work with ACID properties: atomicity, consistency, isolation, durability. Concurrency control such as two-phase locking (2PL) guarantees conflict-serializable schedules. Strict 2PL holds exclusive locks until commit, which avoids cascading aborts.

Indexing. A B+ tree index keeps keys sorted in balanced leaves linked together, which supports range queries in O(log n + k). A hash index supports equality lookups in expected O(1) but not range queries.

SQL joins. An inner join returns rows with matches in both tables. A left outer join keeps all rows of the left table and fills missing right-side values with NULL. GROUP BY with HAVING filters groups after aggregation, while WHERE filters rows before aggregation.
