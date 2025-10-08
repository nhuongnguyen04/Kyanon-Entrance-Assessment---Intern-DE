# Data Pipeline – Khái niệm, Thành phần, So sánh Airflow vs n8n
## I. Khái niệm 
**Data Pipeline** là **chuỗi các bước tự động** nhằm **thu thập, xử lý, lưu trữ và phân phối dữ liệu** từ nguồn gốc (source system) đến đích (destination system), phục vụ các mục tiêu như **phân tích, báo cáo, học máy hoặc ra quyết định kinh doanh.**
### 1. Các thành phần chính của Data Pipeline
- **Ingest (Thu nhận dữ liệu)**: Giai đoạn lấy dữ liệu từ các nguồn khác nhau như cơ sở dữ liệu, API, tệp tin, cảm biến IoT, v.v. Có thể sử dụng các công cụ như Apache Kafka, AWS Kinesis, hoặc các dịch vụ ETL (Extract, Transform, Load) theo batch hoặc real-time.
- **Transform (Chuyển đổi dữ liệu)**: Giai đoạn **xử lý và biến đổi dữ liệu thô** thành định dạng phù hợp cho phân tích hoặc lưu trữ. Điều này có thể bao gồm làm sạch dữ liệu, chuẩn hóa, kết hợp dữ liệu từ nhiều nguồn, và áp dụng logic nghiệp vụ doanh nghiệp. Các công cụ phổ biến bao gồm Apache Spark, dbt, hoặc các dịch vụ ETL.
- **Storage (Lưu trữ dữ liệu)**: Giai đoạn lưu trữ dữ liệu đã được xử lý vào các kho dữ liệu như **data warehouse** (ví dụ: Amazon Redshift, Google BigQuery), **data lake** (ví dụ: AWS S3, Azure Data Lake), hoặc **cơ sở dữ liệu NoSQL** (ví dụ: MongoDB, Cassandra).
- **Orchestration (Điều phối quy trình)**: Giai đoạn quản lý thứ tự, lịch chạy, điều kiện phụ thuộc và retry logic giữa các bước trong pipeline. Các công cụ như Apache Airflow, Prefect, hoặc n8n thường được sử dụng để điều phối các workflow phức tạp.
- **Monitoring (Giám sát)**: Giai đoạn theo dõi trạng thái pipeline, phát hiện lỗi, trễ, hoặc bất thường, gửi cảnh báo đến đội vận hành. Prometheus + Grafana, ELK, Airflow UI, n8n Logs, Datadog là những công cụ phổ biến để giám sát.

## II. So sánh Apache Airflow và n8n trong việc xây dựng Data Pipeline
| Tiêu chí               | Apache Airflow                                      | n8n                                                |
|-----------------------|---------------------------------------------------|---------------------------------------------------|
| Khả năng mở rộng       | Rất tốt, hỗ trợ nhiều worker và executor         | Hạn chế hơn, chủ yếu chạy trên một instance       |
| Cách định nghĩa workflow| Sử dụng Python code để định nghĩa DAGs             | Sử dụng giao diện kéo thả, dễ dàng cho người không biết code |
| Giao diện người dùng   | Giao diện phức tạp, cần thời gian làm quen       | Giao diện trực quan, dễ sử dụng                    |
| Tính linh hoạt        | Rất linh hoạt, hỗ trợ nhiều loại tác vụ           | Hạn chế hơn, chủ yếu tập trung vào tích hợp API    |
| Cộng đồng hỗ trợ      | Cộng đồng lớn, nhiều tài liệu và plugin          | Cộng đồng nhỏ hơn, nhưng đang phát triển nhanh    |
| Chi phí               | Miễn phí, nhưng cần hạ tầng tự quản lý            | Miễn phí cho phiên bản self-hosted, có phí cho cloud |
| Ưu điểm               | - Mạnh mẽ, quản lý dependency tốt<br>- Tích hợp sâu với hệ sinh thái data<br>- Mở rộng dễ dàng | - Dễ sử dụng, thân thiện UI<br>- Có nhiều connector (Google Sheets, Slack, API)<br>- Phù hợp MVP hoặc automation nội bộ |
| Nhược điểm            | Cần kiến thức lập trình, cấu hình phức tạp        | Hạn chế về khả năng mở rộng và tính linh hoạt     |

## III. Ví dụ: Pipeline điển hình trong công ty thương mại điện tử
### 1. Bối cảnh
Công ty muốn **báo cáo doanh thu hằng ngày**, dựa trên dữ liệu đơn hàng từ website bán hàng và hệ thống thanh toán.
### 2. Công cụ sử dụng
- **Ingest**: Apache Kafka (log thanh toán), PostgreSQL (cơ sở dữ liệu OLTP)
- **Transform**: Apache Spark hoặc dbt
- **Storage**: Data Warehouse (PostgreSQL hoặc Snowflake)
- **Orchestration**: Apache Airflow
- **Monitoring**: Airflow UI, Prometheus + Grafana
### 3. Các bước trong Data Pipeline
- **Ingest**: Dữ liệu đơn hàng (order_id, user_id, amount, payment_status, timestamp) được lấy từ hệ thống PostgreSQL (OLTP) và log thanh toán từ Kafka topic.  
- **Transform**: Spark job hoặc dbt model xử lý: loại bỏ đơn bị hủy, join dữ liệu khách hàng, tính tổng doanh thu theo ngày/kênh bán hàng.
- **Storage**: Ghi dữ liệu đã xử lý vào Data Warehouse (PostgreSQL hoặc Snowflake) theo schema fact_sales, dim_customer.
- **Orchestration**: Airflow quản lý workflow: Extract từ source → MinIO (bronze), Transform bằng Spark/dbt → (silver), Load vào warehouse (gold), Gửi thông báo Slack khi hoàn tất.
- **Monitoring**: Airflow UI theo dõi trạng thái task, Prometheus thu thập metric, Grafana hiển thị dashboard cảnh báo nếu job thất bại.