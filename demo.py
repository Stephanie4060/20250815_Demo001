import numpy as np
import pandas as pd
import streamlit as st
# streamlit是網頁套件，可以用來快速建立互動式網頁應用

st.title('標題：DEMO PAGE') #可以去streamlit網站看cheat sheet
st.write('一般文字大小') #相當於python的print
st.write('## 第二層標題') #井號後面一定要有空格 最多六個#
st.write('### 第三層標題')
st.write('#### 第四層標題')
st.write('##### 第五層標題')
st.write('###### 第六層標題')

arr1=np.array([1,2,3,4,5,6])#產生一維陣列
st.write(arr1)

df1=pd.DataFrame([[11,22,33,44],[50,60,70,80]])
st.write(df1)#產生互動式表格 較好
st.table(df1)#產生靜態表格

st.write('## 核取方塊') #可多選
r1 = st.checkbox('外帶')
if r1:
    st.info('外帶')
else:
    st.info('內用')

checks = st.columns(2) #建立兩個欄位
txt = '' #先宣告一個空個字串 可以任意放東西 文字圖片都可
with checks[0]:
    r11 = st.checkbox('選項1')
    if r11:
        txt += '選項1'
with checks[1]:
    r12 = st.checkbox('選項2')
    if r12:
        txt += '選項2'
st.info(txt) #顯示字串 #可以自適應螢幕大小(含手機) 

st.write('## 單選按鈕')
b1 = st.radio('選擇一個飲料', ['咖啡', '果汁', '牛奶'])
st.info(f'你選擇了：{b1}') #f-string格式化字串
b2 = st.radio('選擇一個飲料', ['咖啡', '果汁', '牛奶'],key='b2') #更改key值 有些元件複製貼上時不允許key值一樣
st.info(f'你選擇了：{b2}') #老師範例:st.info(b2)

st.write('## 滑桿')
unm1 = st.slider('請選擇數量：', 1.0 , 5.0 , 3.0 ) #滑桿的最小值、最大值、預設值 #若是整數(1,5) 則滑時只會出現整數 一段一段的跑
st.info(f'你選擇了：{unm1}') #老師範例st.info(num)
unm2 = st.slider('請選擇數量：', 1 , 20 , 10 , step=1 ) #滑桿的最小值、最大值、預設值、一次移動的距離
st.info(f'你選擇了：{unm2}')

st.write('## 下拉選單')
city = st.selectbox('居住地：', ['台北', '台中', '台南', '其他']) #下拉選單
if city == '台北': #==代表比較是否相等 符合條件的意思
    st.info('你選擇了：台北')
elif city == '台中':
    st.info('你選擇了：台中')
elif city == '台南':
    st.info('你選擇了：台南')
else:
    st.info('你選擇了：其他') #有淡藍色框框
    st.write('### OTHERS') #只有文字 #井號後面要加空格

#st.sidebar.元件 側邊欄(左)
city = st.sidebar.selectbox('居住地：', ['台北', '台中', '台南', '其他']) #下拉選單
if city == '台北': #==代表比較是否相等 符合條件的意思
    st.sidebar.info('你選擇了：台北')
elif city == '台中':
    st.sidebar.info('你選擇了：台中')
elif city == '台南':
    st.sidebar.info('你選擇了：台南')
else:
    st.sidebar.info('你選擇了：其他') #有淡藍色框框

st.write('## 按鈕')
a = st.number_input('num...')
b = st.number_input('num...',key='b')
if st.button('相加'):
    st.write('### ', a+b ) #井號後面要加空格


