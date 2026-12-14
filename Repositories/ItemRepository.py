from Services import database
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from Services.logger import Logger


class ItemRepository:

    def __init__(self, connection_factory):
        self.connection_factory = connection_factory

    def get_item(self, item_id):
        query = """SELECT * FROM items WHERE id = %s"""

        with self.connection_factory() as conn:
            cur = conn.cursor()
            data = cur.execute(query, (item_id,))
            res = data.fetchall()
        cur.close()
        conn.close()
        Logger.log(f"Tried to get item with item id {item_id}")

        return res

    def get_item_by_barcode(self, barcode):
        query = """SELECT * FROM items WHERE barcode = %s"""
        with self.connection_factory() as conn:
            cur = conn.cursor()
            data = cur.execute(query, (barcode,))
            res = data.fetchall()
            cur.close()
            conn.close()

            Logger.log(f"Tried to get item with barcode {barcode}")

            return res


    def delete_item(self, item_id):
        query = "DELETE FROM items WHERE id = %s;"

        with self.connection_factory() as conn:
            cur = conn.cursor()
            cur.execute(query, (item_id,))

        cur.close()
        conn.close()
        Logger.log(f"Item removed {item_id}")

        return cur.rowcount  # Returns the number of deleted rows


    def update_item(self, item_id, item_data):

        title = item_data["title"]
        quantity = item_data["quantity"]
        update_date = datetime.now(ZoneInfo("Asia/Jerusalem"))


        query = """UPDATE items SET title = %s , quantity = %s, updated_at = %s  WHERE id = %s;"""

        with self.connection_factory() as conn:
            cur = conn.cursor()
            cur.execute(query, (title, quantity, update_date, item_id))
            conn.commit()
            cur.close()
            conn.close()
            return cur.rowcount



    def get_all_items(self):
        with self.connection_factory() as conn:
            cur = conn.cursor()
            data = cur.execute("SELECT * FROM items")
            res = data.fetchall()
        cur.close()
        conn.close()
        Logger.log("Tried to get all items")

        return res


    def insert_item(self, item_data):

        barcode = item_data["barcode"]
        title = item_data["title"]
        quantity = item_data["quantity"]

        with self.connection_factory() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    'INSERT INTO public."items" (title, quantity, barcode) VALUES (%s, %s, %s)',
                    (title, quantity, barcode)
                )
                Logger.log("Item Inserted " + barcode + " " + title)


