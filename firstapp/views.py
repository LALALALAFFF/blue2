from django.shortcuts import render
from django.http import HttpResponse


def hello_world(request):
    """简单的 Hello World 视图"""
    return HttpResponse("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>LLC的第一个页面</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 40px;
                background-color: #f5f5f5;
            }
            .container {
                max-width: 800px;
                margin: 0 auto;
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            h1 {
                color: #1890ff;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>欢迎来到我的第一个页面！</h1>
            <p>自定义页面</p>
            <p>当前时间：<span id="time"></span></p>
            <button onclick="updateTime()">更新时间</button>

            <script>
                function updateTime() {
                    document.getElementById('time').textContent = new Date().toLocaleString();
                }
                updateTime(); // 初始显示时间
            </script>
        </div>
    </body>
    </html>
    """)


def home_page(request):
    """更复杂的首页视图"""
    context = {
        'title': '我的蓝鲸应用',
        'welcome_message': '欢迎使用蓝鲸平台！',
        'features': ['功能1', '功能2', '功能3'],
    }
    return render(request, 'myapp/home.html', context)