import requests
import json

def test_upload():
    print("=== 测试文件上传 ===")
    
    # 服务器地址
    url = 'http://127.0.0.1:5000/api/upload'
    
    try:
        # 要上传的文件
        with open('data.csv', 'rb') as f:
            files = {'file': f}
            
            # 发送POST请求
            response = requests.post(url, files=files)
            
            # 打印结果
            print("=== 服务器响应 ===")
            result = response.json()
            print(json.dumps(result, indent=2, ensure_ascii=False))
            
            if result['success']:
                print("🎉 测试成功！徽章已生成！")
                print(f"📊 平均步数: {result['average_steps']}")
                print(f"🔐 徽章哈希: {result['badge_hash']}")
            else:
                print("❌ 未达到标准")
                
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_upload()