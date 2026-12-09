# SQL and Databases

## Q: What is the difference between a primary key and a foreign key?
- id: sql-01
- difficulty: easy
- keywords: unique, not null, identifies, row, reference, another table, relationship, referential integrity, parent, child
**Model answer:** A primary key uniquely identifies each row in a table, cannot be NULL and there is only one per table. A foreign key is a column that refers to the primary key of another table, creating a relationship between them and enforcing referential integrity, so you cannot reference a parent row that does not exist.

## Q: Explain INNER JOIN and LEFT JOIN with an example.
- id: sql-02
- difficulty: easy
- keywords: matching, all rows, left table, NULL, unmatched, common, join, both tables, orders, customers
**Model answer:** INNER JOIN returns only rows that have matching values in both tables. LEFT JOIN returns all rows from the left table and the matching rows from the right table, filling right-side columns with NULL where there is no match. For example, customers LEFT JOIN orders lists every customer, including those with no orders.

## Q: What is the difference between WHERE and HAVING?
- id: sql-03
- difficulty: easy
- keywords: filter, rows, groups, GROUP BY, aggregate, before, after, COUNT, SUM
**Model answer:** WHERE filters individual rows before grouping and cannot use aggregate functions. HAVING filters groups after GROUP BY and can use aggregates such as COUNT or SUM. For example, you use WHERE to select a department's employees and HAVING to keep only departments whose average salary is above a value.

## Q: What is the difference between DELETE, TRUNCATE and DROP?
- id: sql-04
- difficulty: easy
- keywords: rows, where, rollback, structure, table, DDL, DML, all rows, remove, schema
**Model answer:** DELETE is a DML command that removes selected rows using a WHERE clause and can be rolled back. TRUNCATE removes all rows quickly, resets identity counters and keeps the table structure. DROP removes the whole table including its structure and indexes.

## Q: What is normalization? Explain 1NF, 2NF and 3NF.
- id: sql-05
- difficulty: medium
- keywords: redundancy, atomic, partial dependency, transitive dependency, primary key, anomalies, 1NF, 2NF, 3NF
**Model answer:** Normalization organises tables to reduce redundancy and avoid update, insert and delete anomalies. 1NF requires atomic values with no repeating groups. 2NF requires 1NF and no partial dependency, so every non-key column depends on the whole primary key. 3NF requires 2NF and no transitive dependency, so non-key columns depend only on the key.

## Q: What is an index and when can it hurt performance?
- id: sql-06
- difficulty: medium
- keywords: speed up, search, B-tree, lookup, slows, insert, update, storage, select, column, full table scan
**Model answer:** An index is a data structure, usually a B-tree, that speeds up searching by avoiding a full table scan. It improves SELECT queries on the indexed columns used in WHERE, JOIN and ORDER BY. However it takes extra storage and slows INSERT, UPDATE and DELETE because the index must be maintained, so you should index selectively.

## Q: What are the ACID properties of a transaction?
- id: sql-07
- difficulty: medium
- keywords: atomicity, consistency, isolation, durability, commit, rollback, all or nothing, transaction, crash
**Model answer:** Atomicity means a transaction is all or nothing. Consistency means it moves the database from one valid state to another. Isolation means concurrent transactions do not interfere with each other. Durability means once committed, the changes survive a crash. A bank transfer, where debit and credit must both happen, is the classic example.

## Q: Write a query to find the second highest salary from an Employee table.
- id: sql-08
- difficulty: hard
- keywords: MAX, subquery, LIMIT, OFFSET, DENSE_RANK, ORDER BY, DESC, distinct, window function, less than
**Model answer:** One approach is a subquery: SELECT MAX(salary) FROM Employee WHERE salary < (SELECT MAX(salary) FROM Employee). Another is SELECT DISTINCT salary FROM Employee ORDER BY salary DESC LIMIT 1 OFFSET 1. A window function approach uses DENSE_RANK() OVER (ORDER BY salary DESC) and picks rank 2, which also handles ties correctly.
