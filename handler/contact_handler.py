import json

from database.db import get_db
from utilis.generate_id import generate_uuid
from smtp_email.emailer import send_notification


class Contact_info_detail:
    def contact_info(self,data):
        try:
            contact_id=generate_uuid()
            conn=get_db()
            cur=conn.cursor()
            cur.execute("insert into contact_details (contact_id,name,email,message) values(%s,%s,%s,%s)",(contact_id,data.name,data.email,data.message))
            conn.commit()
            cur.close()
            conn.close()
            try:
                send_notification(data.name,data.email,data.message)
            except Exception :
                pass
            return {
                "status":"success",
            }
        except Exception as e:
            return {
                "status":"error",
            }

    def get_all_contacts(self):
        try:
            conn=get_db()
            cur=conn.cursor()
            cur.execute("select * from contact_details")
            x=cur.fetchall()
            print(x)
            data=[
                {
                    "contact_id": i[0],
                    "name": i[1],
                    "email": i[2],
                    "message": i[3],
                    "timestamp": str(i[4]),
                }
                for i in x
            ]


            return data
        except Exception as e:
            return {
                "message":f"{str(e)}"
            }
    def update_info(self,data):
        try:
            conn=get_db()
            cur=conn.cursor()
            cur.execute("update contact_details set name=%s,message=%s where email=%s ",(data.name,data.message,data.email))
            conn.commit()
            return {
                "status":"updated",
            }
        except Exception as e:
            return {
                "message":f"{str(e)}"
            }
    def delete_info(self,data):
        try:
            conn=get_db()
            cur=conn.cursor()
            cur.execute("select * from contact_details where contact_id=%s",(data.contact_id,))
            row=cur.fetchone()
            if row:
                 cur.execute("insert into trash (contact_id,name,email,message) values (%s,%s,%s,%s)",(row[0],row[1],row[2],row[3]))
                 cur.execute("delete from contact_details where contact_id=%s",(data.contact_id,))
                 conn.commit()
                 return {
                    "status":"deleted",
                    "message":"visit  trash record"
                 }
            else:
                return {
                    "status":"not found",
                }

        except Exception as e:
            return {
                "message":f"{str(e)}"
            }
    def read_info(self,limit:int,offset:int):
        try:
            conn=get_db()
            cur=conn.cursor()
            cur.execute("select * from contact_details LIMIT %s OFFSET %s",(limit,offset))
            row=cur.fetchall()
            print(row)
            data=[
                {
                    "contact_id":row[0],
                    "name": row[1],
                    "email": row[2],
                    "message": row[3],
                    "timestamp": str(row[4]),
                }
                for i in row
            ]
            return {
                "status":data,
            }
        except Exception as e:
            return {
                "message":f"{str(e)}"
            }

