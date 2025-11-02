# RAG Chatbot Project

## Giới Thiệu
Đây là một dự án Chatbot sử dụng kiến trúc Retrieval Augmented Generation (RAG). Dự án này tích hợp một mô hình ngôn ngữ lớn (LLM) với khả năng truy xuất thông tin từ một kho tri thức để cung cấp các câu trả lời chính xác và có ngữ cảnh hơn.

## Tính Năng Chính
- **Truy vấn LLM:** Tương tác với mô hình ngôn ngữ lớn để tạo ra các phản hồi.
- **Retrieval Augmented Generation (RAG):** Tích hợp tìm kiếm thông tin từ kho tri thức để nâng cao chất lượng câu trả lời.
- **Quản lý Session:** Lưu trữ lịch sử hội thoại cho từng phiên người dùng.
- **API Backend:** Cung cấp các endpoint RESTful để giao tiếp với chatbot.
- **Giao diện người dùng (Frontend):** Giao diện web đơn giản để tương tác với chatbot.

## Cấu Trúc Dự Ách
Dự án được tổ chức thành các thư mục chính sau:

- **`api/`**: Chứa mã nguồn cho API FastAPI, xử lý các yêu cầu từ frontend và điều phối giữa backend và LLM.
  - `main.py`: Định nghĩa các endpoint API và logic xử lý yêu cầu.
- **`backend/`**: Chứa logic nghiệp vụ cốt lõi của chatbot, bao gồm quản lý LLM, RAG và session.
  - `llm_client.py`: Giao tiếp với LLM.
  - `rag.py`: Xử lý logic truy xuất thông tin từ kho tri thức.
  - `session_manager.py`: Quản lý lịch sử hội thoại cho từng session.
  - `setup_and_run_vllm.sh`: Script để thiết lập và chạy vLLM (nếu sử dụng).
- **`frontend/`**: Chứa mã nguồn cho giao diện người dùng web (HTML, CSS, JavaScript).
  - `index.html`: Cấu trúc trang web.
  - `script.js`: Logic tương tác với API backend.
  - `style.css`: Phong cách cho giao diện người dùng.
- **`data_rag/`**: Chứa các tài liệu được sử dụng làm kho tri thức cho RAG.
- **`requirements.txt`**: Danh sách các thư viện Python cần thiết.

## Cài Đặt

### 1. Clone Repository
```bash
git clone <URL_repository_của_bạn>
cd RAG
```

### 2. Cài Đặt Dependencies Backend
```bash
pip install -r requirements.txt
```

### 3. Chuẩn Bị Kho Tri Thức
Đặt các tài liệu của bạn (ví dụ: PDF) vào thư mục `data_rag/`.

### 4. Chạy Backend API
```bash
python api/main.py
```
API sẽ chạy trên `http://0.0.0.0:8001` (hoặc cổng được cấu hình trong `main.py`).

### 5. Chạy Frontend
Mở `frontend/index.html` trong trình duyệt của bạn.

## Sử Dụng
- Mở giao diện người dùng trong trình duyệt.
- Nhập câu hỏi của bạn vào ô chat và nhấn Enter hoặc nút gửi.
- Chatbot sẽ phản hồi dựa trên thông tin từ LLM và kho tri thức RAG.

## Công Nghệ Sử Dụng
- **Backend:** FastAPI, Python
- **Frontend:** HTML, CSS, JavaScript
- **LLM:** (Tên LLM bạn đang sử dụng, ví dụ: OpenAI GPT, LLaMA, vLLM)
- **Database/Session Management:** In-memory dictionary (cần thay thế bằng Redis/DB cho production)

## Đóng Góp
Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và tạo một pull request.

## Giấy Phép
Dự án này được cấp phép theo Giấy phép MIT. Xem file `LICENSE` để biết thêm chi tiết. (Nếu bạn có file LICENSE)
