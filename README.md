# Sokoban - Tìm kiếm trạng thái trong Trí tuệ Nhân tạo

Đồ án giữa kỳ môn **Nhập môn Trí tuệ Nhân tạo (503043)** — Trường Đại học Tôn Đức Thắng
GVHD: ThS. Dung Cẩm Quang — Nhóm 21

![Demo: A* giải map ví dụ của đề](docs/demo.gif)

## Thành viên và phân công
  
|    MSSV  |   Họ và tên  | Nhiệm vụ |
|----------|--------------|----------|
| 52400042 | Lê Trung Bảo | Lõi Task 1 đơn agent (`Problem.py`, `Node.py`, `SearchAlgorithms.py`, `heuristics.py`, `main.py`) và lõi Task 1 cạnh tranh (`CompetitiveProblem.py`, `main.py`, `agent1_controller.py`, `agent2_controller.py`) |
| 52400051 | Nguyễn Anh Khoa | Thực nghiệm độ phức tạp và kiểm chứng heuristic (`run_complexity_experiment.py`, `test_admissibility.py`, `test_consistency.py`) |
| 52400084 | Nguyễn Hoàng Nhiên | Giao diện pygame (`gui.py`, `Renderer.py`, `GameEngine.py`) |

## Cấu trúc thư mục

```
source/
├── README.md
├── Task1_SingleAgent/              Task 1: Sokoban đơn agent (8.0đ)
│   ├── Problem.py                  Định nghĩa bài toán trạng thái (state space)
│   ├── Node.py                     Node trong cây tìm kiếm
│   ├── SearchAlgorithms.py         UCS và A* dùng chung một graph-search
│   ├── heuristics.py               Heuristic tự định nghĩa (không dùng Manhattan/Euclidean)
│   ├── main.py                     Chạy console, in kết quả UCS & A* (không có GUI)
│   ├── gui.py                      Giao diện pygame, xem từng bước lời giải
│   ├── run_complexity_experiment.py  Đo thời gian/nodes expanded trên 5 map, xuất experiment_results.csv
│   ├── test_admissibility.py       Kiểm chứng heuristic admissible
│   ├── test_consistency.py         Kiểm chứng heuristic consistent
│   ├── experiment_results.csv      Kết quả thực nghiệm đã chạy
│   └── maps/                       5 map thử nghiệm + example_map.txt (map ví dụ của đề)
└── Task1_Competitive/               Mở rộng: Sokoban 2 agent cạnh tranh
    ├── main.py                      Nhập số bước n, khởi tạo và chạy ván đấu bằng pygame
    ├── engine/
    │   ├── CompetitiveProblem.py    Trạng thái 2 agent, luật xung đột
    │   ├── GameEngine.py            Vòng lặp mô phỏng, giới hạn thời gian ra quyết định
    │   └── Renderer.py              Vẽ bàn cờ, tô màu hộp theo chủ sở hữu, màn hình kết thúc
    ├── agents/
    │   ├── agent1_controller.py     Bộ điều khiển Agent 1
    │   └── agent2_controller.py     Bộ điều khiển Agent 2
    └── maps/example_map_2agent.txt
```

## Cài đặt

Yêu cầu Python 3.10 trở lên (đã kiểm thử với Python 3.12.6 và pygame 2.6.1, trên cả Windows và macOS 13.7.8).

```
pip install -r Task1_SingleAgent/requirements.txt
pip install -r Task1_Competitive/requirements.txt
```

## Cách chạy

### Task 1 — đơn agent

- **Console (không có GUI):**
  ```
  cd Task1_SingleAgent
  python main.py [đường_dẫn_map]
  ```
  Mặc định dùng `maps/example_map.txt` nếu không truyền tham số. In ra chuỗi hành động, tổng chi phí, số node đã mở rộng và kích thước frontier tối đa cho cả UCS và A*.

- **GUI:**
  ```
  cd Task1_SingleAgent
  python gui.py
  ```
  Luôn chạy trên `maps/example_map.txt`. Phím điều khiển hiển thị ngay trên giao diện:
  `ENTER` giải bài toán bằng thuật toán đang chọn · `U` chọn UCS · `A` chọn A* · `→` bước tiếp · `←` bước lùi · `SPACE` tạm dừng/tiếp tục phát lại tự động · `R` reset · `ESC` thoát.

### Thực nghiệm và kiểm chứng (Yêu cầu 3 và 4 của đề)

Chạy trong thư mục `Task1_SingleAgent`:

- `python run_complexity_experiment.py` — chạy UCS và A* trên 5 map (`map_1box.txt` → `map_5box.txt`), ghi kết quả vào `experiment_results.csv`.
- `python test_admissibility.py` — lấy mẫu các trạng thái có thể tiếp cận được và kiểm tra `h(n) ≤` chi phí thật còn lại.
- `python test_consistency.py` — kiểm tra `h(n) ≤ cost(n, n') + h(n')` giữa các trạng thái kề nhau.

### Task 1 — mở rộng cạnh tranh 2 agent

```
cd Task1_Competitive
python main.py
```
Chương trình sẽ hỏi số bước tối đa `n` qua console, sau đó mở cửa sổ pygame và tự động mô phỏng ván đấu giữa Agent 1 và Agent 2 cho đến khi đạt `n` bước hoặc hết hộp. `ESC` để thoát giữa chừng.

## Định dạng bản đồ (`.txt`)

|     Ký hiệu    | Ý nghĩa |
|----------------|---------|
|      `%`       |  Tường  |
| (khoảng trắng) | Ô trống |
|      `B`       |   Hộp   |
|      `D`       | Ô đích  |
|      `C`       | Hộp đang nằm đúng ô đích |
|      `A`       | Vị trí agent (chỉ dùng cho map Task 1 đơn agent) |
|   `1` / `2`    | Vị trí agent 1 / agent 2 (chỉ dùng cho map Task cạnh tranh) |

## Thuật toán và heuristic

- UCS và A* dùng chung một hàm tìm kiếm trên đồ thị trạng thái (`SearchAlgorithms.graph_search`), chỉ khác nhau ở heuristic được truyền vào (UCS dùng heuristic luôn bằng 0).
- Heuristic tự định nghĩa trong `heuristics.py`: với mỗi hộp, tính khoảng cách ngắn nhất **thật sự trên bản đồ** (BFS trên các ô trống, có tính đến tường) tới ô đích gần nhất, rồi cộng dồn qua tất cả các hộp — không dùng trực tiếp khoảng cách Manhattan hay Euclidean như đề bài không cho phép.
- `test_admissibility.py` và `test_consistency.py` dùng để kiểm chứng heuristic trên thỏa hai tính chất này trước khi dùng cho A*.

### Agent cạnh tranh (Yêu cầu 7)

- **Agent 1** (`agent1_controller.py`): tìm kiếm theo chiều rộng (BFS) trên không gian trạng thái chung (vị trí mình, vị trí các hộp), trả về hành động đầu tiên của đường đi ngắn nhất dẫn tới việc đặt được một hộp vào đích.
- **Agent 2** (`agent2_controller.py`): tìm kiếm tốt nhất trước theo kiểu A* (hàng đợi ưu tiên theo `g + h`), với heuristic là khoảng cách Manhattan tới hộp chưa có chủ gần nhất.
- Cả hai agent tự giới hạn thời gian suy nghĩ ở 0.95s mỗi lượt (trong ngưỡng 1000ms của đề); `GameEngine.step()` in cảnh báo ra console nếu một agent vượt quá 1 giây.

## Luật xử lý va chạm (Yêu cầu 6)

Toàn bộ luật được xử lý tập trung trong `CompetitiveProblem.result()`:

- Hai agent không thể cùng đi vào một ô, và không thể đổi chỗ xuyên qua nhau trong cùng một lượt — nếu xảy ra, cả hai giữ nguyên vị trí lượt đó.
- Nếu cả hai agent cùng đẩy hộp (khác nhau) tới chung một ô đích trong cùng một lượt, cả hai hành động đẩy đó bị huỷ.
- Hộp được gán chủ sở hữu (agent) khi được đẩy vào đúng ô đích; một agent vẫn có thể đẩy hộp ra khỏi ô đích mà agent kia vừa đặt (hộp mất chủ, điểm số cập nhật lại), đúng theo luật "có thể đẩy hộp đối phương ra khỏi vị trí đã đặt".

## Kết quả thực nghiệm (Yêu cầu 3)

Dữ liệu lấy trực tiếp từ `experiment_results.csv`:

|      Map     | Số hộp | UCS - nodes | A* - nodes | Cost tối ưu |
|--------------|--------|-------------|------------|-------------|
| map_1box.txt |   1    |     6       |    4       |      2      |
| map_2box.txt |   2    |    30       |   18       |      5      |
| map_3box.txt |   3    |    149      |   60       |      8      |
| map_4box.txt |   4    |    642      |   185      |     11      |
| map_5box.txt |   5    |    2754     |   549      |     14      |

A* luôn mở rộng ít node hơn UCS trên cùng một map và hai thuật toán luôn tìm ra cùng một chi phí tối ưu — phù hợp với việc heuristic đã được kiểm chứng là admissible và consistent.

Trên map ví dụ của đề (`example_map.txt`, dùng trong GUI và video demo): UCS mở rộng 494987 node, A* mở rộng 89072 node, cả hai cùng tìm ra lời giải tối ưu 34 bước.

## Demo

- Video demo: xem đường dẫn trong `demo.txt`.
- Bài thuyết trình: `presentation.pdf`.