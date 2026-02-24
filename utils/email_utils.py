"""
邮件发送工具模块
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from config import SMTP_SERVER, SMTP_PORT, EMAIL_ACCOUNT, EMAIL_PASSWORD, EMAIL_TO


def send_email(subject: str, body: str, html: bool = False) -> dict:
    """
    发送邮件
    """
    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = EMAIL_ACCOUNT
        msg['To'] = EMAIL_TO
        
        if html:
            part = MIMEText(body, 'html', 'utf-8')
        else:
            part = MIMEText(body, 'plain', 'utf-8')
        
        msg.attach(part)
        
        server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
        server.login(EMAIL_ACCOUNT, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ACCOUNT, [EMAIL_TO], msg.as_string())
        server.quit()
        
        return {"success": True, "message": "Email sent successfully"}
    
    except Exception as e:
        return {"success": False, "error": str(e)}


def send_tech_trend_report(report_content: str) -> dict:
    """
    发送科技趋势报告邮件
    """
    today = datetime.now().strftime("%Y-%m-%d")
    subject = f"[市场洞察] {today} - 科技趋势报告"
    
    html_body = f"""
    <html>
    <head>
        <meta charset="utf-8">
        <style>
            body {{ font-family: Arial, sans-serif; line-height: 1.6; }}
            .container {{ max-width: 800px; margin: 0 auto; padding: 20px; }}
            h1 {{ color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }}
            h2 {{ color: #34495e; margin-top: 30px; }}
            .date {{ color: #7f8c8d; font-size: 14px; }}
            .content {{ margin-top: 20px; }}
            .footer {{ margin-top: 40px; padding-top: 20px; border-top: 1px solid #eee; color: #7f8c8d; font-size: 12px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>科技趋势报告</h1>
            <p class="date">日期: {today}</p>
            <div class="content">
                {report_content}
            </div>
            <div class="footer">
                <p>此邮件由自动化市场分析系统发送</p>
                <p>仅供参考，不构成投资建议</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    return send_email(subject, html_body, html=True)
