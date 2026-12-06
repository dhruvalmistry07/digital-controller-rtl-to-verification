Assumptions

Every assumption below is stated before any change is made to the data, so every later result can be traced back to them. Items marked "observed" come directly from practice-data.csv; items marked "decided" are design choices made for this specification.

Input and field assumptions

1. Source file is data/original/practice-data.csv with 16 records and 6 fields: case_id, reset, enable, input_a, input_b, expected_output (observed).
2. The 16 records cover all 16 combinations of the four inputs exactly once, so the file is a complete truth table (observed, checked by src/build_truth_table.py).
3. case_id is a synthetic identifier and is kept as text (data-dictionary.csv).
4. All values are fictional practice values and carry no units. Each field is a single logic bit (observed).
5. Valid values for reset, enable, input_a and input_b are the characters 0 and 1 only (decided).
6. A blank or missing input is never replaced by a default. It is reported as INVALID with reason MISSING_INPUT (decided, so that data problems are never hidden).
7. Any value other than 0 or 1 is reported as INVALID with reason OUT_OF_RANGE (decided).

Logic assumptions

8. Output is 1 for exactly one input combination: reset=0, enable=1, input_a=1, input_b=1 (observed, row T08).
9. Specified function: output = (NOT reset) AND enable AND input_a AND input_b (derived, minterm m7 with bit order reset, enable, input_a, input_b).
10. reset has priority over every other input: whenever reset=1 the output is 0 (observed, rows T09 to T16).
11. enable gates the function: with enable=0 the output is 0 (observed, rows T01 to T04 and T09 to T12).

Clock and reset assumptions

12. practice-data.csv has no clock column and each record is a stable, independent input combination. The specification is therefore treated as combinational and level-sensitive. No clock is required and no setup or hold timing is specified (decided).
13. Reset is active-high: reset=1 means the controller is held in reset (observed from row behaviour, decided as the polarity convention).
14. Reset acts as an immediate override on the output (asynchronous in behaviour): the output is 0 as soon as reset=1, without waiting for a clock edge (decided, consistent with assumption 12).
15. If this specification is later implemented as a clocked block, the conventions to carry over are: active-high reset, reset has priority over enable, and the output value for each input combination stays exactly as in the truth table. The choice of synchronous or asynchronous reset in that implementation is a separate design decision and is not part of this specification (decided).
16. There is no internal state in this specification. The output depends only on the present value of the four inputs (decided).

Out of scope

17. No RTL is simulated or synthesized in this repository. The deliverable is the truth table, the clock and reset assumptions and the validation evidence.
18. No real data, credentials or personal information are used anywhere in this repository.
