from django.db import models

class GuestMessage(models.Model):
    name = models.CharField(max_length=100, verbose_name="الاسم")
    message = models.TextField(verbose_name="الرسالة")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإرسال")
    
    def __str__(self):
        return f"{self.name} - {self.created_at.strftime('%d/%m/%Y')}"
    
    class Meta:
        verbose_name = "رسالة ضيف"
        verbose_name_plural = "رسائل الضيوف"
        ordering = ['-created_at']

class Guest(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم الضيف")
    email = models.EmailField(blank=True, null=True, verbose_name="البريد الإلكتروني")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="رقم الهاتف")
    is_attending = models.BooleanField(default=False, verbose_name="سيحضر")
    plus_one = models.BooleanField(default=False, verbose_name="مع ضيف")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name