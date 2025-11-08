from flask import Flask, request, jsonify, render_template_string
import pandas as pd
import hashlib
import json
from datetime import datetime

app = Flask(__name__)

# 简单的HTML表单用于测试
HTML_FORM = '''
<!DOCTYPE html>
<html>
<head>
    <title>StepChain - 测试上传</title>
</head>
<body>
    <h1>StepChain 步数徽章系统</h1>
    <p>上传你的步数CSV文件来获得数字徽章！</p>
    
    <form action="/api/upload" method="post" enctype="multipart/form-data">
        <input type="file" name="file" accept=".csv">
        <br><br>
        <input type="submit" value="上传并获取徽章">
    </form>
    
    <hr>
    <h3>测试说明：</h3>
    <p>确保你的CSV文件包含 'steps' 列</p>
    <p>示例data.csv内容：</p>
    <pre>
user_id,steps,date
user001,9000,2024-11-01
user001,7000,2024-11-02
user001,8500,2024-11-03
    </pre>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_FORM)

@app.route('/api/upload', methods=['POST'])
def handle_upload():
    try:
        # 检查是否有文件被上传
        if 'file' not in request.files:
            return jsonify({'success': False, 'message': '没有上传文件'})
        
        uploaded_file = request.files['file']
        
        # 检查文件名是否为空
        if uploaded_file.filename == '':
            return jsonify({'success': False, 'message': '未选择文件'})
        
        # 读取CSV数据
        df = pd.read_csv(uploaded_file)
        print("=== 读取到的数据 ===")
        print(df)
        
        # 计算平均步数
        average_steps = df['steps'].mean()
        print(f"=== 平均步数: {average_steps} ===")
        
        # 判断是否达到8000步标准
        if average_steps >= 8000:
            # 生成徽章数据
            badge_data = {
                "id": f"badge_{int(datetime.now().timestamp())}",
                "name": "健走达人徽章",
                "type": "HealthyLife",
                "score": round(average_steps, 2),
                "owner": "user_wallet_address",
                "issue_date": datetime.now().isoformat(),
                "criteria": "日均步数达到8000步以上"
            }
            
            # 将徽章数据转换为JSON字符串
            badge_json = json.dumps(badge_data, sort_keys=True, ensure_ascii=False)
            
            # 计算徽章的SHA-256哈希值
            badge_hash = hashlib.sha256(badge_json.encode()).hexdigest()
            
            # 保存徽章JSON文件
            badge_filename = f'badge_{badge_data["id"]}.json'
            with open(badge_filename, 'w', encoding='utf-8') as f:
                f.write(badge_json)
            
            # 返回HTML格式的成功页面
            success_html = f'''
            <h1>🎉 恭喜！获得徽章！</h1>
            <p>平均步数: <strong>{round(average_steps, 2)}</strong></p>
            <p>徽章哈希: <code>{badge_hash}</code></p>
            <p>徽章已保存为: <code>{badge_filename}</code></p>
            <a href="/">返回上传页面</a>
            '''
            return success_html
            
        else:
            # 返回HTML格式的失败页面
            fail_html = f'''
            <h1>😅 未达到标准</h1>
            <p>平均步数: <strong>{round(average_steps, 2)}</strong> (需要8000步以上)</p>
            <a href="/">重新上传</a>
            '''
            return fail_html
            
    except Exception as e:
        print(f"错误: {str(e)}")
        error_html = f'''
        <h1>❌ 处理错误</h1>
        <p>错误信息: {str(e)}</p>
        <a href="/">返回上传页面</a>
        '''
        return error_html

if __name__ == '__main__':
    print("=== StepChain 后端服务启动中 ===")
    print("访问 http://127.0.0.1:5000")
    print("现在你可以通过网页上传文件了！")
    app.run(debug=True)