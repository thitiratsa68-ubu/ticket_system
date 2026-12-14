# payments/views.py
import time
from django.http import HttpResponse
# สมมติว่ามีโมเดล Order: from orders.models import Order


def process_payment(request, order_id):
    time.sleep(2)

    # ตัวอย่าง: อัปเดตสถานะ Order เป็น PAID
    # order = Order.objects.get(id=order_id)
    # order.status = "PAID"
    # order.save()

    return HttpResponse(
        f"<h1>Payments App</h1>"
        f"<p>ชำระเงินคำสั่งซื้อ #{order_id} สำเร็จ! สร้าง QR Code และส่งอีเมลตั๋วเรียบร้อยแล้ว</p>"
    )