import requests
import os

def download_and_split(url, output_dir, max_lines=1000):
    """
    下载URL内容并分割成多个小于max_lines的文件
    """
    try:
        print(f"正在下载: {url}")
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        content = response.text
        lines = content.strip().split('\n')
        
        if not lines:
            print(f"警告: {url} 没有内容")
            return
        
        total_lines = len(lines)
        print(f"下载完成，共 {total_lines} 行")
        
        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)
        
        # 从URL提取文件名作为基础名称
        filename = url.split('/')[-1].replace('.txt', '')
        
        # 分割文件
        file_count = 0
        for i in range(0, total_lines, max_lines):
            file_count += 1
            chunk = lines[i:i + max_lines]
            
            output_filename = f"{filename}_{file_count}.txt"
            output_path = os.path.join(output_dir, output_filename)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(chunk))
            
            print(f"已创建: {output_filename} ({len(chunk)} 行)")
        
        print(f"共分割成 {file_count} 个文件\n")
        
    except requests.RequestException as e:
        print(f"下载失败 {url}: {e}\n")

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    cn_ipv4_list = [
        'https://ispip.clang.cn/all_cn.txt',
        'https://ispip.clang.cn/all_cn_apnic.txt'
    ]
    
    cn_ipv6_list = [
        'https://ispip.clang.cn/all_cn_ipv6.txt',
        'https://ispip.clang.cn/all_cn_ipv6_apnic.txt'
    ]
    
    ipv4_output_dir = os.path.join(base_dir, 'ipv4_split')
    ipv6_output_dir = os.path.join(base_dir, 'ipv6_split')
    
    print("=" * 50)
    print("开始处理 IPv4 列表")
    print("=" * 50)
    for url in cn_ipv4_list:
        download_and_split(url, ipv4_output_dir)
    
    print("=" * 50)
    print("开始处理 IPv6 列表")
    print("=" * 50)
    for url in cn_ipv6_list:
        download_and_split(url, ipv6_output_dir)
    
    print("=" * 50)
    print("所有任务完成！")
    print("=" * 50)

if __name__ == '__main__':
    main()
