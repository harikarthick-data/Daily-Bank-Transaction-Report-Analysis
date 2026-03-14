import schedule
import time
from datetime import datetime
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import os
from sqlalchemy import create_engine

def fetch_data():
    user = 'root'
    password = '1234'
    host = 'localhost'         
    port = 3306                
    database = 'project'

    engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}:3306/{database}")
    df=pd.read_excel(r"C:\Users\abira\OneDrive\Documents\Bank daily report.xlsx")
    df.dropna(ignore_index=True,inplace=True)
    df.to_sql("bank1",con=engine,if_exists="replace",index=False)
    print(len(df))

    return df


def create_charts(df):
    os.makedirs("bank_report", exist_ok=True)
    today = datetime.now().strftime('%Y%m%d')



    Trans_drcr = df.groupby('Transaction_Type')['Amount'].sum().reset_index()
    plt.pie(Trans_drcr['Amount'],labels=Trans_drcr['Transaction_Type'],autopct='%1.1f%%',startangle=90)
    plt.title('Debit vs Credit')
    plt.ylabel('')
    plt.savefig(f"bank_report/Trans_drcr_{today}.png")
    plt.show()
    plt.close()



    Mode_trans = df.groupby('Transaction_Mode')['Amount'].sum().reset_index()
    plt.bar(Mode_trans['Transaction_Mode'],Mode_trans['Amount'] ,color='blue')
    plt.title('Transaction mode analysis')
    plt.xlabel('Transaction mode')
    plt.ylabel('Total amount')
    plt.savefig(f"bank_report/Mode_trans_{today}.png")
    plt.show()
    plt.close()


    hour_trans = df.groupby('Transaction_Time').size()
    plt.plot(hour_trans.index,hour_trans.values,marker='o')
    plt.title("Hourly Bank Transaction")
    plt.xlabel('hours')
    plt.ylabel('no of trans')
    plt.savefig(f"bank_report/hour_trans_{today}.png")
    plt.show()
    plt.close()

   

    acc_type = df.groupby('Customer_Type')['Account_Type'].count().reset_index()
    plt.pie(acc_type['Account_Type'],labels=acc_type['Customer_Type'],autopct='%1.1f%%',startangle=90)
    plt.title('Account Type vs Customer Type')
    plt.ylabel('')
    plt.savefig(f"bank_report/acc_type_{today}.png")
    plt.show()
    plt.close()

    

def job():
    print(f"Running dashboard at {datetime.now()}")
    data=fetch_data()
    create_charts(data)

job()
schedule.every().day.at("18:00").do(job)

print("Scheduler started... Waiting for 6 PM")
while True:
    schedule.run_pending()
    time.sleep(60)








