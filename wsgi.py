# Vercel Python WSGI Entry Point
from server import app as application

# 导出 application 给 Vercel
app = application
