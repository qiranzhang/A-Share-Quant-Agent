import akshare as ak
import google.generativeai as genai
import os
from dotenv import load_dotenv

# 加载 .env 文件里的隐藏密码
load_dotenv()


# 2. 从环境里拿出密码
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ⚠️ 临时测试工具：看看密码到底读出来了没有
# print(f"【Debug】我读取到的 API Key 前五位是: {str(GEMINI_API_KEY)[:5]}")



# ==========================================
# 1. 测试 AkShare：抓取真实市场数据
# ==========================================
print("正在通过 AkShare 抓取 A 股数据...")
try:
    # 获取实时 A 股行情快照
    stock_data = ak.stock_zh_a_spot_em()
    # 找一只大家都认识的股票测试一下，比如贵州茅台（600519）
    moutai_data = stock_data[stock_data['代码'] == '600519']
    current_price = moutai_data['最新价'].values[0]
    print(f"✅ AkShare 测试成功！贵州茅台当前价格：{current_price} 元\n")
except Exception as e:
    print(f"❌ AkShare 抓取失败，请检查网络: {e}\n")

# ==========================================
# 2. 测试 Gemini API：连接 AI 大脑
# ==========================================
# 注意：你需要去 Google AI Studio 申请一个免费的 API Key
# 把它替换掉下面的 "YOUR_API_KEY_HERE"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

print("正在呼叫 Gemini 大脑...")
try:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-2.5-flash') # 使用响应速度最快的模型
    
    # 结合我们刚刚抓到的数据，给 AI 发一条消息
    prompt = f"我正在用 Python 写量化交易程序，目前已经成功抓取到了贵州茅台的最新价格是 {current_price} 元。请用一句简短的话祝贺我迈出搭建 AI 投资助手的第一步，并祝我在接下来的半年里顺利达成 5% 到 10% 的阶段性稳健收益目标！"
    
    response = model.generate_content(prompt)
    print(f"✅ Gemini 回复：\n{response.text}")
except Exception as e:
    print(f"❌ Gemini 连接失败，请检查 API Key 是否正确填写: {e}")