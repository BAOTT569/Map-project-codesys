# CODESYS 2D Architecture Mapper

[English](#english) | [Tiếng Việt](#tiếng-việt)

> **Live Web App (GitHub Pages):** [https://baott569.github.io/Map-project-codesys/](https://www.google.com/search?q=https%3A%2F%2Fbaott569.github.io%2FMap-project-codesys%2F)

---

## English

An interactive 2D web tool for analyzing, signal-tracing, and visualizing large-scale **CODESYS V3.5** projects (supports 400,000+ line PLCopen XML files and native WebVisu `.export` screens). Runs **100% locally in your browser** with zero backend — your PLC source code never leaves your machine.

### Key Features

- **2D Architecture Map**: Hub-centered automatic layout, Semantic Zoom (LOD), **Trace Lock** mode with an illuminated halo around the locked root node, plus filters by block type (`PRG`, `FB`, `FUN`, `GVL/NVL`, `DUT`) and link type (`Call`, `Write`, `Read`, `Type`).
- **IEC 61131-3 Logic Analyzer (`ST`, `SFC`, `LD`, `FBD`, `CFC`)**: Extracts `Method`, `Property (Get/Set)`, `Action`, `{attribute '...'}` pragmas, and renders interactive 2D CFC/FBD schematics alongside source code.
- **Watcher (2-Way Call Chain)**: Inspects *Callers → Root Block → Callees* and isolates individual call branches for rapid debugging.
- **Data Flow**: Traces read/write flows for global variables (`GVL`/`NVL`) and flags multi-writer conflicts (`>1 Writer`).
- **Device & Network Tree**: Renders hierarchical industrial hardware topologies (`PROFINET`, `EtherCAT / Beckhoff`, `Modbus TCP`, I/O modules).
- **Cross-Reference (`PRG` / `GVL` / `NVL`)**: Scans the entire project to pinpoint exact variable usage lines, prioritized as `PRG → GVL/NVL → FB/FUN`.
- **1:1 HMI / WebVisu Viewer**:
  - Reconstructs HMI screens at exact `(X, Y, Z)` coordinates and dimensions, supporting nested sub-frames and `MAIN` / `FRAME` / `DIALOG` classification.
  - Loads local `visu` image folders (`SVG` / `PNG` / `BMP`) to render real backgrounds and equipment graphics.
  - Supports free drag-to-pan and wheel-to-zoom navigation.
  - Click **Find PRG / GVL** on any HMI element to jump directly to the target node on the 2D Map with Trace Lock enabled.
- **Bilingual UI (`VI` / `EN`)**: Switch instantly between Vietnamese and English directly from the top toolbar.

### Project Structure

```text
Map-project-codesys/
├── index.html                          # Main web app (browser / GitHub Pages)
├── server.py                           # Local offline Python HTTP server
├── scripts/
│   └── extract_hmi_from_export.py      # Extracts WebVisu HMI JSON from CODESYS .export
├── README.md                           # Bilingual documentation (EN / VI)
├── LICENSE                             # MIT License
└── .gitignore                          # Protects proprietary PLC files from Git commits
```

### Quick Start

#### Option 1: Run Online via GitHub Pages
Open directly in your browser without any installation:

```text
https://baott569.github.io/Map-project-codesys/
```

#### Option 2: Run Locally (Offline) with `server.py`
Clone the repository and run with **Python 3** (standard library only, no external packages):

```bash
git clone https://github.com/BAOTT569/Map-project-codesys.git
cd Map-project-codesys
python server.py
```

- Starts a local server at `http://127.0.0.1:5500/` and automatically opens your default browser.
- If port `5500` is already in use, the script automatically picks an available port and prints the URL in the terminal.
- Press `Ctrl + C` in the terminal to stop the server.

**Video Guide — Starting the Local Server (`server.py`):**

https://github.com/user-attachments/assets/e3ed357e-bc6d-4541-9116-5f9118ce454a

### Exporting Data from CODESYS V3.5

#### Step 1: Export & Load PLCopen XML
1. Open your project in **CODESYS V3.5**.
2. Select the root `Device` (or `Application`) node in the project tree → go to **Project → Export PLCopenXML...** to save a `.xml` file.
3. In the web app, click **Load PLCopen XML** (or drag and drop the `.xml` file onto the page).

**Video Guide — Exporting a CODESYS Project:**

https://github.com/user-attachments/assets/ccb6d79a-19f8-4c60-9c45-b8ebe039f1f5

#### Step 2: Extract & Load HMI / WebVisu JSON (Optional)
Because PLCopen XML does not include full WebVisu coordinates and visual properties, export a native CODESYS `.export` file:

1. In **CODESYS V3.5**, select `Visualization` (or `Application`) → go to **Project → Export...** to save a `.export` file.
2. Run the included Python script to convert `.export` to JSON:
   ```bash
   python scripts/extract_hmi_from_export.py path/to/your_project.export codesys_hmi_export.json
   ```
3. Open the **HMI / WebVisu** tab in the web app:
   - Click **Load HMI JSON** and select the generated `codesys_hmi_export.json`.
   - *(Optional)* Click **Visu Images** and select your `PlcLogic/visu` folder to display background SVGs and equipment icons.

**Video Guide — Generating the HMI JSON File:**

https://github.com/user-attachments/assets/da153078-5aae-4357-8481-936038ad504e

### Deploying Your Own Copy to GitHub Pages

1. Push your files to `https://github.com/BAOTT569/Map-project-codesys`:
   ```bash
   git init
   git add .
   git commit -m "Initial release: CODESYS 2D Architecture Mapper"
   git branch -M main
   git remote add origin https://github.com/BAOTT569/Map-project-codesys.git
   git push -u origin main
   ```
2. Go to **Settings → Pages** → under **Build and deployment**, select Branch **`main`** and folder **`/ (root)`** → click **Save**.

### Privacy & Security

- **100% Client-Side**: All `.xml`, `.json`, and `visu` image files are parsed strictly in your local browser memory — nothing is uploaded.
- **Built-in `.gitignore` Protection**: Automatically excludes `*.project`, `*.projectarchive`, `*.export`, `*.xml`, `codesys_hmi_export.json`, and `visu/` so proprietary factory PLC code is not accidentally pushed to GitHub.

### License

Released under the [MIT License](https://www.google.com/search?q=LICENSE).

---

## Tiếng Việt

Công cụ web 2D tương tác giúp phân tích, dò tín hiệu và trực quan hóa dự án **CODESYS V3.5** quy mô lớn (hỗ trợ file PLCopen XML hơn 400.000 dòng và giao diện WebVisu `.export`). Ứng dụng chạy **100% cục bộ trên trình duyệt**, không cần backend và không gửi mã nguồn PLC ra ngoài.

### Tính năng chính

- **Bản đồ kiến trúc 2D (Architecture Map)**: Tự động bố trí các khối theo tâm điểm kết nối (Hub), hỗ trợ Semantic Zoom (LOD), chế độ **Khóa dò (Trace Lock)** làm nổi bật nhánh liên kết kèm viền sáng quanh khối gốc, lọc theo loại khối (`PRG`, `FB`, `FUN`, `GVL/NVL`, `DUT`) và loại dây (`Call`, `Write`, `Read`, `Type`).
- **Phân tích Logic IEC 61131-3 (`ST`, `SFC`, `LD`, `FBD`, `CFC`)**: Bóc tách đầy đủ `Method`, `Property (Get/Set)`, `Action`, chỉ thị `{attribute '...'}` và vẽ sơ đồ mạch CFC/FBD trực quan song song với mã nguồn.
- **Watcher (Chuỗi gọi 2 chiều)**: Quan sát nhanh chuỗi *Ai gọi → Khối gốc → Gọi tới* và cô lập từng nhánh để dò lỗi logic.
- **Luồng dữ liệu (Data Flow)**: Theo dõi luồng đọc/ghi của từng biến toàn cục (`GVL`/`NVL`) và cảnh báo các biến bị ghi đồng thời từ nhiều nơi (`>1 Writer`).
- **Thiết bị & Mạng (Device Tree)**: Vẽ sơ đồ cây phần cứng công nghiệp (`PROFINET`, `EtherCAT / Beckhoff`, `Modbus TCP`, Module I/O).
- **Cross-Reference (`PRG` / `GVL` / `NVL`)**: Quét toàn bộ dự án để chỉ rõ dòng lệnh gọi biến, ưu tiên thứ tự `PRG → GVL/NVL → FB/FUN`.
- **HMI / WebVisu 1:1**:
  - Vẽ lại màn hình HMI theo đúng tọa độ `(X, Y, Z)` và kích thước, hỗ trợ lồng Frame con, phân loại `MAIN`, `FRAME`, `DIALOG`.
  - Hỗ trợ nạp thư mục ảnh `visu` (`SVG`/`PNG`/`BMP`) để hiển thị đầy đủ hình nền, biểu tượng thiết bị.
  - Kéo thả (Pan) và phóng to/thu nhỏ (Zoom) tự do trên khung vẽ HMI.
  - Bấm **Tìm PRG / GVL** ngay từ phần tử HMI để nhảy thẳng về đúng khối trên Bản đồ 2D và tự động khóa dò.
- **Giao diện song ngữ (`VI` / `EN`)**: Chuyển đổi tức thì giữa Tiếng Việt và Tiếng Anh ngay trên thanh công cụ góc phải.

### Cấu trúc thư mục

```text
Map-project-codesys/
├── index.html                          # Ứng dụng web chính (trình duyệt / GitHub Pages)
├── server.py                           # Web server cục bộ bằng Python chuẩn (tự mở trình duyệt)
├── scripts/
│   └── extract_hmi_from_export.py      # Script tách dữ liệu HMI/WebVisu từ file .export
├── README.md                           # Tài liệu hướng dẫn song ngữ Anh–Việt
├── LICENSE                             # Giấy phép mã nguồn mở MIT
└── .gitignore                          # Chặn file dự án PLC nội bộ tránh đẩy nhầm lên GitHub
```

### Cách chạy ứng dụng

#### Cách 1: Chạy trực tuyến qua GitHub Pages (khuyên dùng)
Mở trực tiếp trên trình duyệt mà không cần cài đặt:

```text
https://baott569.github.io/Map-project-codesys/
```

#### Cách 2: Chạy cục bộ (Offline) bằng `server.py`
Clone dự án và chạy bằng **Python 3** (chỉ dùng thư viện chuẩn, không cần cài thêm gói ngoài):

```bash
git clone https://github.com/BAOTT569/Map-project-codesys.git
cd Map-project-codesys
python server.py
```

- Script sẽ tự khởi chạy máy chủ tại `http://127.0.0.1:5500/` và tự động mở trình duyệt.
- Nếu cổng `5500` đang bị chiếm (ví dụ bởi VS Code Live Server), script tự động chọn một cổng trống khác và in đường dẫn ra màn hình terminal.
- Nhấn `Ctrl + C` trong terminal để dừng server.

**Video hướng dẫn chạy server (`server.py`):**

https://github.com/user-attachments/assets/e3ed357e-bc6d-4541-9116-5f9118ce454a

> **Lưu ý:** Bạn cũng có thể mở trực tiếp file `index.html` bằng trình duyệt (Chrome/Edge), tuy nhiên chạy qua `server.py` sẽ tránh bị cache cũ khi chỉnh sửa mã nguồn.

### Hướng dẫn xuất dữ liệu từ CODESYS V3.5

#### Bước 1: Xuất và nạp file PLCopen XML
1. Mở dự án trong **CODESYS V3.5**.
2. Chọn nút gốc `Device` (hoặc `Application`) trên cây dự án → vào menu **Project → Export PLCopenXML...** để lưu ra file `.xml`.
3. Trên ứng dụng web, bấm **Nạp PLCopen XML** (hoặc kéo thả file `.xml` trực tiếp vào cửa sổ trình duyệt).

**Video hướng dẫn xuất file dự án CODESYS:**

https://github.com/user-attachments/assets/ccb6d79a-19f8-4c60-9c45-b8ebe039f1f5

#### Bước 2: Tách và nạp giao diện HMI / WebVisu (tùy chọn)
Do chuẩn PLCopen XML không lưu trọn vẹn tọa độ và thuộc tính đồ họa của WebVisu, bạn cần xuất thêm file `.export` gốc của CODESYS:

1. Trong **CODESYS V3.5**, chọn nhánh `Visualization` (hoặc toàn bộ `Application`) → vào **Project → Export...** để xuất file `.export`.
2. Chạy script Python đi kèm để chuyển đổi sang JSON:
   ```bash
   python scripts/extract_hmi_from_export.py path/to/your_project.export codesys_hmi_export.json
   ```
3. Mở tab **HMI / WebVisu** trên ứng dụng web:
   - Bấm **Nạp HMI JSON** và chọn file `codesys_hmi_export.json` vừa tạo.
   - *(Nếu HMI có hình nền/biểu tượng thiết bị)* Bấm **Ảnh visu** và chọn thư mục `PlcLogic/visu` xuất ra từ thiết bị PLC hoặc thư mục dự án CODESYS.

**Video hướng dẫn tạo file JSON HMI:**

https://github.com/user-attachments/assets/da153078-5aae-4357-8481-936038ad504e

### Cập nhật lên GitHub & bật GitHub Pages

1. Đẩy mã nguồn lên repository `https://github.com/BAOTT569/Map-project-codesys`:
   ```bash
   git init
   git add .
   git commit -m "Initial release: CODESYS 2D Architecture Mapper"
   git branch -M main
   git remote add origin https://github.com/BAOTT569/Map-project-codesys.git
   git push -u origin main
   ```
2. Vào **Settings → Pages** trên GitHub → ở mục **Build and deployment**, chọn Branch **`main`** và thư mục **`/ (root)`** → bấm **Save**.

### Bảo mật & Quyền riêng tư

- **Không tải file lên máy chủ**: Mọi thao tác đọc file `.xml`, `.json` và thư mục ảnh `visu` đều thực hiện hoàn toàn trong bộ nhớ trình duyệt của máy bạn.
- **Bảo vệ mã nguồn nội bộ**: File `.gitignore` đã mặc định bỏ qua `*.project`, `*.projectarchive`, `*.export`, `*.xml`, `codesys_hmi_export.json` và thư mục `visu/` để tránh đẩy nhầm dữ liệu nhà máy lên repository công khai.

### Giấy phép

Phát hành theo giấy phép [MIT](https://www.google.com/search?q=LICENSE).
