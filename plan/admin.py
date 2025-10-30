from django.contrib import admin

from plan.models import (
    AssemblyBatch,
    AssemblyBatchConstructionGroup,
    ConstructionGroup,
    ConstructionObject,
    CustomerOrder,
    ProjectCipher,
)




@admin.register(ConstructionObject)
class ConstructionObjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'number', 'name', 'weight')
    # list_display_links = ('id', 'name', 'number')
    # search_fields = ('name', 'number', 'external_id',)
    # readonly_fields = ('external_id',)
    # list_editable = ('weight',)
    # list_filter = ('invest_project',)


@admin.register(ProjectCipher)
class ProjectCipherAdmin(admin.ModelAdmin):
    list_display = ('id', 'number', 'name')
    # list_display_links = ('id', 'name', 'number')
    # search_fields = ('name', 'number', 'external_id',)
    # readonly_fields = ('external_id',)


@admin.register(ConstructionGroup)
class ConstructionGroupAdmin(admin.ModelAdmin):
    list_display = ('id', 'number', 'name')
    # list_display_links = ('id', 'name', 'external_id', 'number')
    # search_fields = ('name', 'number', 'external_id',)
    # readonly_fields = ('external_id',)


@admin.register(CustomerOrder)
class CustomerOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'number', 'name', 'account',)
    # fields = ('number', 'name', 'account', 'start', 'finish')
    # list_filter = ('assembly_batch',)
    # list_display_links = ('id', 'name', 'number')
    # search_fields = ('name', 'number', 'external_id')
    # readonly_fields = ('external_id',)


@admin.register(AssemblyBatch)
class AssemblyBatchAdmin(admin.ModelAdmin):
    list_display = ('id', 'number', 'name', 'project_cipher', 'weight')
    # list_display_links = ('id', 'name', 'number')
    # search_fields = ('name', 'number', 'external_id',)
    # readonly_fields = ('external_id',)
    # list_editable = ('weight',)
    # list_filter = ('project_cipher', 'construction_object',)


@admin.register(AssemblyBatchConstructionGroup)
class AssemblyBatchConstructionGroupAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'assembly_batch', 'construction_group', 'weight')
    # list_display_links = ('id', 'name', 'assembly_batch', 'construction_group')
    # search_fields = ('name', 'number', 'external_id',)
    # readonly_fields = ('external_id',)
    # list_editable = ('weight',)
    # list_filter = ('assembly_batch__construction_object', 'assembly_batch__project_cipher', 'construction_group',)