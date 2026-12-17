# Basic MLOps: Xây dựng quy trình tự động huấn luyện lại mô hình với SageMaker Pipelines

## 1. Thông tin đề tài

- **Môn học:** Cloud Computing (Điện toán đám mây).
- **Học kỳ:** HK1 năm học 2026–2027.
- **Giảng viên hướng dẫn:** Huỳnh Xuân Phụng.
- **Môi trường triển khai:** AWS Academy Learner Lab.
- **Khu vực triển khai:** us-east-1 (N. Virginia).
- **Thời gian thực hiện:** 4 tuần.

## 2. Giới thiệu đề tài

Đề tài tập trung xây dựng hệ thống tự động huấn luyện lại mô hình Machine Learning khi có dữ liệu mới được tải lên Amazon S3.

Hệ thống sử dụng Amazon SageMaker Pipelines để tự động hóa các giai đoạn tiền xử lý dữ liệu, huấn luyện, đánh giá và đăng ký mô hình đạt yêu cầu vào Model Registry.

## 3. Mục tiêu đề tài

- Xây dựng quy trình Machine Learning tự động trên AWS.
- Tự động kích hoạt quá trình huấn luyện khi có dữ liệu mới.
- Tiền xử lý và chuẩn hóa dữ liệu đầu vào.
- Huấn luyện mô hình dự đoán giá trị mua hàng.
- Đánh giá chất lượng mô hình trước khi đăng ký.
- Quản lý ít nhất hai phiên bản mô hình trên Model Registry.
- Giám sát hoạt động hệ thống và tối ưu chi phí sử dụng AWS.

## 4. Công nghệ và dịch vụ sử dụng

| Dịch vụ | Chức năng |
|---|---|
| Amazon S3 | Lưu trữ dữ liệu, mô hình và kết quả đánh giá |
| Amazon SageMaker AI | Xử lý dữ liệu và huấn luyện mô hình |
| SageMaker Pipelines | Điều phối quy trình Machine Learning |
| SageMaker Model Registry | Quản lý các phiên bản mô hình |
| Amazon EventBridge | Phát hiện sự kiện dữ liệu mới |
| AWS Lambda | Kích hoạt quy trình huấn luyện lại |
| AWS IAM (LabRole) | Quản lý quyền truy cập tài nguyên |
| Amazon CloudWatch | Giám sát hoạt động và nhật ký hệ thống |
| Amazon VPC | Cung cấp nền tảng mạng |

## 5. Kiến trúc hệ thống

Luồng hoạt động dự kiến:

Amazon S3 → Amazon EventBridge → AWS Lambda → SageMaker Pipeline → Model Registry.

SageMaker Pipeline bao gồm năm bước:

1. **Processing Step:** Tiền xử lý dữ liệu.
2. **Training Step:** Huấn luyện mô hình.
3. **Evaluation Step:** Đánh giá chất lượng mô hình.
4. **Condition Step:** Kiểm tra mô hình có đạt điều kiện đăng ký hay không.
5. **RegisterModel Step:** Đăng ký mô hình đạt yêu cầu vào Model Registry.

## 6. Bộ dữ liệu và mô hình Machine Learning

- **Bộ dữ liệu:** Shopping Trends Dataset.
- **Số lượng bản ghi:** 3.900.
- **Số lượng thuộc tính:** 19.
- **Bài toán:** Dự đoán giá trị mua hàng của khách hàng.
- **Loại bài toán:** Hồi quy (Regression).
- **Biến mục tiêu:** Purchase Amount (USD).
- **Thuật toán dự kiến:** XGBoost Regression.
- **Ngôn ngữ lập trình:** Python.
- **Chỉ số đánh giá:** RMSE, MAE và R².
- **Loại instance:** ml.m5.large.

### Phân chia dữ liệu

| Tên tập dữ liệu | Số bản ghi | Mục đích |
|---|---:|---|
| data_v1.csv | 2.320 | Huấn luyện mô hình ban đầu |
| data_v2.csv | 995 | Mô phỏng dữ liệu mới để huấn luyện lại |
| test.csv | 585 | Kiểm thử và đánh giá mô hình |
| Tổng cộng | 3.900 | Toàn bộ dữ liệu |

## 7. Cấu trúc thư mục dự kiến

| Thư mục | Chức năng |
|---|---|
| data/ | Lưu trữ bộ dữ liệu |
| scripts/ | Mã nguồn tiền xử lý, huấn luyện và đánh giá |
| pipeline/ | Mã nguồn xây dựng SageMaker Pipeline |
| lambda/ | Mã nguồn AWS Lambda Function |
| eventbridge/ | Cấu hình Amazon EventBridge |
| docs/ | Báo cáo và sơ đồ kiến trúc |
| screenshots/ | Hình ảnh minh chứng thực hành |
| worklogs/ | Nhật ký thực hiện công việc hàng tuần |

## 8. Kế hoạch thực hiện

### Tuần 1: Nghiên cứu và thiết lập nền tảng

- Nghiên cứu các dịch vụ AWS liên quan.
- Phân tích yêu cầu và thiết kế kiến trúc hệ thống.
- Kiểm tra IAM LabRole, VPC và Security Group.
- Khởi tạo Amazon S3 Bucket.
- Gắn Tags quản lý tài nguyên.
- Chuẩn bị bộ dữ liệu.
- Khảo sát SageMaker, Lambda và EventBridge.
- Khởi tạo GitHub Repository.

### Tuần 2: Triển khai chức năng chính

- Xây dựng mã nguồn tiền xử lý dữ liệu.
- Triển khai huấn luyện mô hình XGBoost.
- Xây dựng chức năng đánh giá mô hình.
- Xây dựng SageMaker Pipeline.
- Kiểm thử từng thành phần.
- Đăng ký phiên bản mô hình đầu tiên nếu đạt điều kiện đánh giá.

### Tuần 3: Tích hợp và tự động hóa

- Cấu hình Amazon EventBridge.
- Xây dựng AWS Lambda Function.
- Tự động kích hoạt Pipeline khi có dữ liệu mới.
- Kiểm thử quá trình huấn luyện lại.
- Đăng ký phiên bản mô hình thứ hai nếu đạt điều kiện đánh giá.
- Tích hợp giám sát bằng Amazon CloudWatch.
- Kiểm tra bảo mật hệ thống.

### Tuần 4: Kiểm thử và hoàn thiện

- Kiểm thử toàn bộ hệ thống.
- Đánh giá kết quả thực nghiệm.
- Tối ưu chi phí sử dụng AWS.
- Dọn dẹp tài nguyên không cần thiết.
- Hoàn thiện báo cáo tổng kết.
- Chuẩn bị video demo và bảo vệ đề tài.

## 9. Quản lý tài nguyên và bảo mật

- Project Tag: BasicMLOps.
- Owner Tag: 22110229.
- IAM Role: LabRole.
- Region: us-east-1.
- Instance: ml.m5.large.
- Không tạo IAM User hoặc IAM Role mới.
- Không công khai dữ liệu trên Amazon S3.
- Không đưa thông tin xác thực AWS lên GitHub.
- Dừng hoặc xóa tài nguyên không cần thiết sau mỗi buổi thực hành.
- Theo dõi và báo cáo chi phí sử dụng AWS.

## 10. Sử dụng công cụ trí tuệ nhân tạo

ChatGPT được sử dụng để hỗ trợ nghiên cứu công nghệ, thiết kế kiến trúc hệ thống, xây dựng mã nguồn, phân tích dữ liệu, xử lý lỗi và soạn thảo tài liệu báo cáo.

Sinh viên trực tiếp triển khai, cấu hình và kiểm thử các tài nguyên trên AWS Academy Learner Lab, đồng thời chịu trách nhiệm hiểu và giải thích toàn bộ mã nguồn, cấu hình được sử dụng trong đề tài.

## 11. Tiến độ thực hiện

- [x] Khảo sát môi trường AWS Academy Learner Lab.
- [x] Kiểm tra IAM LabRole.
- [x] Khảo sát VPC và Security Group.
- [x] Khởi tạo Amazon S3 Bucket.
- [x] Thiết lập cấu trúc lưu trữ S3.
- [x] Gắn Tags Project và Owner.
- [x] Chuẩn bị bộ dữ liệu.
- [x] Khảo sát Amazon SageMaker AI.
- [x] Kiểm tra hạn mức instance ml.m5.large.
- [x] Khảo sát AWS Lambda và EventBridge.
- [x] Khởi tạo GitHub Repository.
- [ ] Hoàn thiện cấu trúc mã nguồn.
- [ ] Xác nhận dữ liệu đã được tải lên S3.
- [ ] Hoàn thiện sơ đồ kiến trúc.
- [ ] Hoàn thiện báo cáo tuần 1.
- [ ] Triển khai SageMaker Pipeline.
- [ ] Tích hợp quy trình tự động huấn luyện lại.
- [ ] Hoàn thiện báo cáo tổng kết và video demo.

**Trạng thái dự án: Đang thực hiện – Tuần 1.**
