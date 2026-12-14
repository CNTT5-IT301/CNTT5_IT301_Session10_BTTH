# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Nhật ký đã đầy (`log_size=3`, sẵn 3 dòng), ghi thêm `"SU_CO HV2001"` và kiểm tra thứ tự `list(room.log)` | `test_em_note_order_and_full_log` | FAIL (`AssertionError`): `list(room.log)` ra `['SU_CO HV2001', 'DEN HV2001', 'DEN HV2002']` — ngược quy ước (mới ở trái) và đẩy mất dòng mới nhất `'VAO HV2001'` thay vì dòng cũ nhất | **sửa** | Dòng 10: `room.log.appendleft(text)` vi phạm quy ước `ExamRoom.log` (cũ ở trái, mới ở phải). Đổi thành `room.log.append(text)`. | PASS: `list(room.log)` đúng bằng `['DEN HV2002', 'VAO HV2001', 'SU_CO HV2001']` |
| `peek_next` | Hàng chờ rỗng (`room.waiting` không có phần tử) | `test_em_peek_next_empty_waiting` | FAIL (`IndexError: deque index out of range`) thay vì trả `None` | **sửa** | Dòng 15: `return room.waiting[0]` không kiểm tra rỗng. Thêm `if not room.waiting: return None` trước khi trả `room.waiting[0]`. | PASS: trả về `None` khi hàng chờ rỗng |
| `move_all_to_backup` | Hàng chờ rỗng (`test_em_move_all_to_backup_empty`) và hàng chờ rất dài `n = 25 000, 50 000, 100 000` (`do_thoi_gian.py`) | `test_em_move_all_to_backup_empty` & `do_thoi_gian.py` | Đúng kết quả khi rỗng, nhưng thời gian tăng bậc hai `O(n²)`: 40.61 ms → 178.58 ms (4.40x) → 732.13 ms (4.10x) | **loại bỏ** | Dòng 23–27: chuyển sang `list` rồi lặp `queue.pop(0)` tốn `O(n²)` (mỗi `pop(0)` tốn `O(n)`). Loại bỏ vòng lặp `pop(0)`, viết lại `O(n)`: `moved = list(room.waiting); room.waiting.clear(); return moved`. | PASS; thời gian `O(n)`: 0.20 ms → 0.42 ms (2.06x) → 0.82 ms (1.95x) |
| `waiting_position` | Hàng chờ rỗng, đầu hàng, cuối hàng, mã không tồn tại | `test_waiting_position`, `test_em_waiting_position_empty` | PASS: trả `None` khi rỗng hoặc không thấy, trả đúng vị trí đếm từ 1, không làm đổi hàng chờ, độ phức tạp `O(n)` hợp lý | **giữ** | Không có lỗi, giữ nguyên toàn bộ hàm. | PASS |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | 40.61 | - | 0.20 | - |
| 50 000 | 178.58 | 4.40x | 0.42 | 2.06x |
| 100 000 | 732.13 | 4.10x | 0.82 | 1.95x |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: `8 passed in 0.01s`

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

4 test AI viết sẵn chỉ kiểm tra trường hợp đẹp với dữ liệu rất nhỏ (`n = 3`), chưa thử biên (hàng chờ rỗng, nhật ký đã đầy) và chỉ kiểm tra thành viên (`in room.log`) thay vì thứ tự (`list(room.log)`). Do đó các lỗi sập chương trình (`IndexError`), lệch quy ước đầu-cuối của `deque(maxlen=...)`, và độ phức tạp `O(n²)` đều bị bỏ sót.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: Kiểm tra 4 hàm trong `ai_phong_thi.py` theo các trường hợp biên (hàng chờ rỗng, nhật ký đầy, hàng chờ dài), viết test `test_em_*` và script đo thời gian `do_thoi_gian.py`.
- Chỗ không đồng ý và bằng chứng: Không đồng ý với lời giải thích của AI trong docstring `ai_phong_thi.py` rằng "`note` dùng `appendleft` để dòng mới nhất luôn ở vị trí 0 cho tiện", vì `ExamRoom.log` quy ước dòng cũ ở trái, dòng mới ở phải; khi nhật ký đầy, `appendleft` đẩy mất dòng mới nhất ở bên phải (chứng minh bởi `test_em_note_order_and_full_log`).
