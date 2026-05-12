import random
import time
import sys
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# 設定 matplotlib 支持中文字體
matplotlib.rcParams['font.sans-serif'] = ['Microsoft YaHei',
                                          'SimHei', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False

# ==================== 排序演算法實作 ====================


def counting_sort(arr):
    """Counting Sort - 計數排序"""
    if not arr:
        return arr

    max_val = max(arr)
    min_val = min(arr)
    count_range = max_val - min_val + 1

    # 初始化計數陣列
    count = [0] * count_range

    # 計算每個數字出現的次數
    for num in arr:
        count[num - min_val] += 1

    # 計算累積計數
    for i in range(1, count_range):
        count[i] += count[i - 1]

    # 構建結果陣列
    result = [0] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        num = arr[i]
        idx = count[num - min_val] - 1
        result[idx] = num
        count[num - min_val] -= 1

    return result


def radix_sort(arr):
    """Radix Sort - 基數排序 (LSD, 10 進位)"""
    if not arr:
        return arr

    def counting_sort_by_digit(arr, exp):
        """根據特定位數進行計數排序"""
        n = len(arr)
        output = [0] * n
        count = [0] * 10

        # 計算每個數字在該位數上出現的次數
        for num in arr:
            digit = (num // exp) % 10
            count[digit] += 1

        # 計算累積計數
        for i in range(1, 10):
            count[i] += count[i - 1]

        # 從後往前構建結果陣列
        for i in range(n - 1, -1, -1):
            digit = (arr[i] // exp) % 10
            idx = count[digit] - 1
            output[idx] = arr[i]
            count[digit] -= 1

        return output

    max_val = max(arr)
    exp = 1

    # 對每一位數進行計數排序
    while max_val // exp > 0:
        arr = counting_sort_by_digit(arr, exp)
        exp *= 10

    return arr


# ==================== 實驗主程式 ====================

def run_experiment():
    """執行排序演算法比較實驗"""

    # 實驗參數
    DATA_SIZE = 1_000_000  # 1M
    MAX_VALUE = 65535      # 16-bit integer max value

    print(f"正在生成 {DATA_SIZE:,} 個 16-bit integer...")
    data = [random.randint(0, MAX_VALUE) for _ in range(DATA_SIZE)]

    # 複製資料用於不同的排序演算法
    data_builtin = data.copy()
    data_counting = data.copy()
    data_radix = data.copy()

    results = {}

    # 1. Python 內建 sorted()
    print("\n[1/3] 測試 Python 內建 sorted()...")
    sys.stdout.flush()
    start = time.time()
    sorted_builtin = sorted(data_builtin)
    time_builtin = time.time() - start
    results['Python sorted()'] = time_builtin
    print(f"      ✓ 完成！耗時: {time_builtin:.4f} 秒")
    sys.stdout.flush()

    # 2. Counting Sort
    print("\n[2/3] 測試 Counting Sort...")
    sys.stdout.flush()
    start = time.time()
    sorted_counting = counting_sort(data_counting)
    time_counting = time.time() - start
    results['Counting Sort'] = time_counting
    print(f"      ✓ 完成！耗時: {time_counting:.4f} 秒")
    sys.stdout.flush()

    # 3. Radix Sort
    print("\n[3/3] 測試 Radix Sort...")
    sys.stdout.flush()
    start = time.time()
    sorted_radix = radix_sort(data_radix)
    time_radix = time.time() - start
    results['Radix Sort'] = time_radix
    print(f"      ✓ 完成！耗時: {time_radix:.4f} 秒")
    sys.stdout.flush()

    # 驗證排序正確性
    print("\n驗證排序結果...")
    assert sorted_builtin == sorted_counting, "Counting Sort 結果不正確"
    assert sorted_builtin == sorted_radix, "Radix Sort 結果不正確"
    print("✓ 所有排序結果都正確！")

    return results


def generate_html_report(results):
    """產生 HTML 報告並嵌入圖表"""

    # 建立圖表
    fig, ax = plt.subplots(figsize=(10, 6))

    methods = list(results.keys())
    times = list(results.values())
    colors = ['#3498db', '#e74c3c', '#2ecc71']

    bars = ax.bar(methods, times, color=colors, alpha=0.7,
                  edgecolor='black', linewidth=2)

    # 在柱子上標示數值
    for bar, time_val in zip(bars, times):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{time_val:.4f}s',
                ha='center', va='bottom', fontsize=11, fontweight='bold')

    ax.set_ylabel('執行時間 (秒)', fontsize=12, fontweight='bold')
    ax.set_title('排序演算法效能比較 (1,000,000 個 16-bit integers)',
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_ylim(0, max(times) * 1.15)
    ax.grid(axis='y', alpha=0.3, linestyle='--')

    plt.tight_layout()

    # 保存為 PNG 圖片
    chart_path = Path('sorting_chart.png')
    plt.savefig(chart_path, dpi=150, bbox_inches='tight')
    print(f"\n圖表已保存到: {chart_path.absolute()}")

    # 轉換圖片為 Base64
    import base64
    with open(chart_path, 'rb') as f:
        chart_base64 = base64.b64encode(f.read()).decode('utf-8')

    # 產生 HTML
    html_content = f"""<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>排序演算法效能比較</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }}
        
        .container {{
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            overflow: hidden;
            max-width: 1000px;
            width: 100%;
        }}
        
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px 30px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 32px;
            margin-bottom: 10px;
        }}
        
        .header p {{
            font-size: 16px;
            opacity: 0.95;
        }}
        
        .content {{
            padding: 40px 30px;
        }}
        
        .chart-container {{
            text-align: center;
            margin-bottom: 40px;
        }}
        
        .chart-container img {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
        }}
        
        .results-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 30px;
        }}
        
        .results-table th {{
            background-color: #f5f5f5;
            padding: 15px;
            text-align: left;
            font-weight: 600;
            border-bottom: 2px solid #e0e0e0;
        }}
        
        .results-table td {{
            padding: 12px 15px;
            border-bottom: 1px solid #e0e0e0;
        }}
        
        .results-table tr:hover {{
            background-color: #f9f9f9;
        }}
        
        .results-table tr:last-child td {{
            border-bottom: none;
        }}
        
        .method-name {{
            font-weight: 500;
            color: #333;
        }}
        
        .time-value {{
            color: #667eea;
            font-weight: 600;
            font-size: 16px;
        }}
        
        .time-bar {{
            display: inline-block;
            height: 20px;
            background: linear-gradient(90deg, #3498db, #667eea);
            border-radius: 5px;
            margin-left: 10px;
            vertical-align: middle;
        }}
        
        .bar-1 {{ width: 80px; }}
        .bar-2 {{ width: {min(200, (results.get('Radix Sort', 0.0001) / min(results.values())) * 80)}px; }}
        .bar-3 {{ width: {min(200, (results.get('Counting Sort', 0.0001) / min(results.values())) * 80)}px; }}
        
        .stats {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .stat-card {{
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }}
        
        .stat-label {{
            color: #666;
            font-size: 14px;
            margin-bottom: 8px;
        }}
        
        .stat-value {{
            color: #333;
            font-size: 24px;
            font-weight: bold;
        }}
        
        .footer {{
            background: #f5f5f5;
            padding: 20px 30px;
            text-align: center;
            color: #666;
            font-size: 14px;
            border-top: 1px solid #e0e0e0;
        }}
        
        @media (max-width: 768px) {{
            .stats {{
                grid-template-columns: 1fr;
            }}
            
            .header h1 {{
                font-size: 24px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 排序演算法效能比較</h1>
            <p>對 1,000,000 個 16-bit integers 進行排序性能測試</p>
        </div>
        
        <div class="content">
            <div class="chart-container">
                <img src="data:image/png;base64,{chart_base64}" alt="排序效能圖表">
            </div>
            
            <div class="stats">
                <div class="stat-card">
                    <div class="stat-label">最快的演算法</div>
                    <div class="stat-value">{min(results, key=results.get)}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">平均執行時間</div>
                    <div class="stat-value">{np.mean(list(results.values())):.4f}s</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">最慢/最快比率</div>
                    <div class="stat-value">{max(results.values()) / min(results.values()):.2f}x</div>
                </div>
            </div>
            
            <h2 style="margin-bottom: 15px;">詳細結果</h2>
            <table class="results-table">
                <thead>
                    <tr>
                        <th>排序方法</th>
                        <th>執行時間 (秒)</th>
                        <th>相對效能</th>
                    </tr>
                </thead>
                <tbody>
"""

    min_time = min(results.values())
    for method, time_val in results.items():
        ratio = time_val / min_time
        html_content += f"""                    <tr>
                        <td class="method-name">{method}</td>
                        <td class="time-value">{time_val:.4f}s</td>
                        <td>{ratio:.2f}x</td>
                    </tr>
"""

    html_content += """                </tbody>
            </table>
            
            <div style="background: #e8f4f8; padding: 15px; border-left: 4px solid #3498db; border-radius: 5px; margin-bottom: 20px;">
                <h3 style="color: #3498db; margin-bottom: 8px;">📊 演算法說明</h3>
                <ul style="margin-left: 20px; color: #555; line-height: 1.8;">
                    <li><strong>Python sorted()：</strong> Python 內建排序函數，使用 Timsort 演算法</li>
                    <li><strong>Counting Sort：</strong> 非比較排序，適合小範圍整數，時間複雜度 O(n+k)</li>
                    <li><strong>Radix Sort：</strong> 基數排序，對多位整數進行排序，時間複雜度 O(d×n)</li>
                </ul>
            </div>
        </div>
        
        <div class="footer">
            <p>✨ 實驗產生時間：{time.strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p>資料規模：1,000,000 個 16-bit integers | 值域：0 ~ 65,535</p>
        </div>
    </div>
</body>
</html>
"""

    # 保存 HTML
    html_path = Path('sorting_report.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"HTML 報告已保存到: {html_path.absolute()}")
    return html_path


# ==================== 主程式 ====================

if __name__ == "__main__":
    print("=" * 60)
    print("排序演算法效能比較實驗")
    print("=" * 60)

    # 執行實驗
    results = run_experiment()

    # 列出結果
    print("\n" + "=" * 60)
    print("實驗結果摘要")
    print("=" * 60)
    for method, time_val in results.items():
        print(f"{method:20} : {time_val:.4f} 秒")

    fastest = min(results, key=results.get)
    print(f"\n🏆 最快的演算法：{fastest}")

    # 產生 HTML 報告
    print("\n正在產生 HTML 報告...")
    html_path = generate_html_report(results)

    print("\n" + "=" * 60)
    print("實驗完成！")
    print(f"請在瀏覽器中開啟: {html_path.absolute()}")
    print("=" * 60)
