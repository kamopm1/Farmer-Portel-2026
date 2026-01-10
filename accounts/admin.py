from django.contrib import admin
from .models import Contact
from .models import NewsletterSubscriber,Product,Profile
from .models import Booking

admin.site.register(Booking)
admin.site.register(Contact)
admin.site.register(NewsletterSubscriber)
admin.site.register(Product)
admin.site.register(Profile)
