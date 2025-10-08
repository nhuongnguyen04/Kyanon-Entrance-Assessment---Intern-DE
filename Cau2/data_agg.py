import pandas as pd
import numpy as np
import os

## Đọc dữ liệu từ file CSV 
def read_and_process_csv(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File {file_path} không tồn tại.")
    
    df = pd.read_csv(file_path)
    
    # Kiểm tra các cột cần thiết
    required_columns = ['order_id', 'order_date','customer_id','amount', 'status']
    for col in required_columns:
        if col not in df.columns:
            raise KeyError(f" Dataframe phải có cột: {col}")
    
    # Xử lý dữ liệu thiếu
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
    df = df.dropna(subset=['amount'])
    
    return df
## Lọc các đơn hàng có status = completed.
def filter_completed_orders(df):
    if 'status' not in df.columns:
        raise KeyError(" Dataframe phải có cột 'status'.")
    completed_orders = df[df['status'] == 'completed']
    
    print(f"\nSố lượng đơn hàng hoàn thành: {len(completed_orders)}")
    print(completed_orders.head())
    return completed_orders

## Tính tổng amount theo ngày và xuất ra file report.csv
def aggregate_amount_by_date(df):
    if 'order_date' not in df.columns or 'amount' not in df.columns:
        raise KeyError(" Dataframe phải có cột 'order_date' và 'amount'.")
    
    # Chuyển đổi cột order_date sang định dạng datetime
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    # Tính tổng amount theo ngày
    daily_report = df.groupby(df['order_date'].dt.date)['amount'].sum().reset_index()
    daily_report.columns = ['date', 'total_amount']
    
    print("\nBáo cáo tổng amount theo ngày:")
    print(daily_report)
    
    return daily_report

def save_report_to_csv(df, output_file):
    df.to_csv(output_file, index=False)
    print(f"\nBáo cáo đã được lưu vào file: {output_file}")
    
if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, 'orders.csv')
    output_file = os.path.join(script_dir, 'report.csv')
    
    # Bước 1: Đọc và xử lý dữ liệu
    df = read_and_process_csv(input_file)
    
    # Bước 2: Lọc các đơn hàng có status = completed
    completed_orders = filter_completed_orders(df)
    
    # Bước 3: Tính tổng amount theo ngày
    daily_report = aggregate_amount_by_date(completed_orders)
    
    # Bước 4: Lưu báo cáo ra file CSV
    save_report_to_csv(daily_report, output_file)