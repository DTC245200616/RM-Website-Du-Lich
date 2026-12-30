# Ma trận truy vết

[Tổng quan](../README.md) · [Mục tiêu](pham-vi.md) · [Bảng yêu cầu](bang.md)

Trong mỗi hàng, các ca được liệt kê theo thứ tự AC1, AC2 và các AC tiếp theo, nếu có.

| Mục tiêu | Nhóm | Mã và đặc tả | Phụ thuộc | Mốc | Ca kiểm thử |
|---|---|---|---|---|---|
| BR-01 | E1 | [FR-01](dac-ta.md#fr-01) | — | M1 | [TC-FR-01-01](kiem-thu.md#tc-fr-01-01) · [TC-FR-01-02](kiem-thu.md#tc-fr-01-02) |
| BR-01 | E1 | [FR-02](dac-ta.md#fr-02) | [FR-01](dac-ta.md#fr-01) | M1 | [TC-FR-02-01](kiem-thu.md#tc-fr-02-01) · [TC-FR-02-02](kiem-thu.md#tc-fr-02-02) |
| BR-01 | E1 | [FR-03](dac-ta.md#fr-03) | — | M1 | [TC-FR-03-01](kiem-thu.md#tc-fr-03-01) · [TC-FR-03-02](kiem-thu.md#tc-fr-03-02) |
| BR-01 | E1 | [FR-04](dac-ta.md#fr-04) | — | M1 | [TC-FR-04-01](kiem-thu.md#tc-fr-04-01) · [TC-FR-04-02](kiem-thu.md#tc-fr-04-02) |
| BR-02 | E2 | [FR-05](dac-ta.md#fr-05) | — | M2 | [TC-FR-05-01](kiem-thu.md#tc-fr-05-01) · [TC-FR-05-02](kiem-thu.md#tc-fr-05-02) |
| BR-02 | E2 | [FR-06](dac-ta.md#fr-06) | [FR-03](dac-ta.md#fr-03), [FR-05](dac-ta.md#fr-05) | M2 | [TC-FR-06-01](kiem-thu.md#tc-fr-06-01) · [TC-FR-06-02](kiem-thu.md#tc-fr-06-02) |
| BR-02 | E2 | [FR-07](dac-ta.md#fr-07) | [FR-06](dac-ta.md#fr-06) | M2 | [TC-FR-07-01](kiem-thu.md#tc-fr-07-01) · [TC-FR-07-02](kiem-thu.md#tc-fr-07-02) |
| BR-02 | E2 | [FR-08](dac-ta.md#fr-08) | [FR-07](dac-ta.md#fr-07) | M2 | [TC-FR-08-01](kiem-thu.md#tc-fr-08-01) · [TC-FR-08-02](kiem-thu.md#tc-fr-08-02) |
| BR-03 | E3 | [FR-09](dac-ta.md#fr-09) | [FR-07](dac-ta.md#fr-07) | M3 | [TC-FR-09-01](kiem-thu.md#tc-fr-09-01) · [TC-FR-09-02](kiem-thu.md#tc-fr-09-02) |
| BR-03 | E3 | [FR-10](dac-ta.md#fr-10) | [FR-08](dac-ta.md#fr-08), [FR-09](dac-ta.md#fr-09) | M3 | [TC-FR-10-01](kiem-thu.md#tc-fr-10-01) · [TC-FR-10-02](kiem-thu.md#tc-fr-10-02) |
| BR-03 | E3 | [FR-11](dac-ta.md#fr-11) | [FR-09](dac-ta.md#fr-09), [FR-10](dac-ta.md#fr-10) | M3 | [TC-FR-11-01](kiem-thu.md#tc-fr-11-01) · [TC-FR-11-02](kiem-thu.md#tc-fr-11-02) |
| BR-03 | E3 | [FR-12](dac-ta.md#fr-12) | [FR-09](dac-ta.md#fr-09), [FR-10](dac-ta.md#fr-10) | M3 | [TC-FR-12-01](kiem-thu.md#tc-fr-12-01) · [TC-FR-12-02](kiem-thu.md#tc-fr-12-02) |
| BR-01 | E4 | [NFR-01](dac-ta.md#nfr-01) | [FR-01](dac-ta.md#fr-01) | M1 | [TC-NFR-01-01](kiem-thu.md#tc-nfr-01-01) · [TC-NFR-01-02](kiem-thu.md#tc-nfr-01-02) |
| BR-04 | E4 | [NFR-02](dac-ta.md#nfr-02) | [FR-05](dac-ta.md#fr-05), [FR-08](dac-ta.md#fr-08) | M2 | [TC-NFR-02-01](kiem-thu.md#tc-nfr-02-01) · [TC-NFR-02-02](kiem-thu.md#tc-nfr-02-02) |
| BR-02 | E4 | [NFR-03](dac-ta.md#nfr-03) | [FR-07](dac-ta.md#fr-07) | M2 | [TC-NFR-03-01](kiem-thu.md#tc-nfr-03-01) · [TC-NFR-03-02](kiem-thu.md#tc-nfr-03-02) |
| BR-04 | E4 | [NFR-04](dac-ta.md#nfr-04) | [FR-03](dac-ta.md#fr-03), [FR-06](dac-ta.md#fr-06) | M2 | [TC-NFR-04-01](kiem-thu.md#tc-nfr-04-01) · [TC-NFR-04-02](kiem-thu.md#tc-nfr-04-02) |
