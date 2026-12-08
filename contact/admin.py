from django.contrib import admin, messages
from contact import models

# Register your models here.

@admin.register(models.Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'phone', 'show')
    search_fields = ('id', 'first_name', 'last_name')
    list_per_page = 50
    list_max_show_all = 200
    list_editable = 'show',
    actions = ['hide_contacts', 'show_contacts']


    @admin.action(description='Ocultar contatos selecionados')
    def hide_contacts(self, request, queryset):
        updated = queryset.update(show=False)
        self.message_user(
            request,
            f'{updated} contato(s) ocultado(s).',
            messages.SUCCESS,
        )


    @admin.action(description='Mostrar contatos selecionados')
    def show_contacts(self, request, queryset):
        updated = queryset.update(show=True)
        self.message_user(
            request,
            f'{updated} contato(s) agora visível(is).',
            messages.SUCCESS,
        )   



@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    ordering = ('-id',)

