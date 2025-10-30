# from django.contrib.auth import get_user_model
from django.db import models


class ClassifierBase(models.Model):
    """
    Базовый классификатор
    """
    name = models.CharField(verbose_name='Наименование', default=None, null=False, unique=False, max_length=256)
    number = models.CharField(verbose_name='Номер', default=None, null=False, unique=True, max_length=256)

    class Meta:
        abstract = True


class InvestProject(ClassifierBase):
    shortname = models.CharField(verbose_name='Краткое наименование', default=None, null=False, unique=True,
                                 max_length=256)
    weight = models.IntegerField(verbose_name='Вес, кг', default=0, null=False, unique=False)


class ConstructionObject(ClassifierBase):
    address = models.CharField(verbose_name='Адрес', default=None, null=True, unique=False, max_length=256)
    invest_project = models.ForeignKey(InvestProject, verbose_name='Инвестпроект', on_delete=models.CASCADE,
                                       null=False, related_name='ConstructionObject_InvestProject')
    weight = models.IntegerField(verbose_name='Вес, кг', default=0, null=False, unique=False)


class ConstructionGroup(ClassifierBase):
    class Meta:
        verbose_name = verbose_name_plural = "⌷ Группа конструкций"

    def __str__(self):
        return f"ГК: {self.name}"


class ProjectCipher(ClassifierBase):
    construction_object = models.ForeignKey(ConstructionObject, verbose_name='Объект строительства',
                                            on_delete=models.CASCADE,
                                            null=False, related_name='ProjectCipher_ConstructionObject')


class AssemblyBatch(ClassifierBase):
    construction_object = models.ForeignKey(ConstructionObject, verbose_name='Объект строительства',
                                            on_delete=models.CASCADE, default=None,
                                            null=True, related_name='AssemblyBatch_ConstructionObject', blank=True)
    project_cipher = models.ForeignKey(ProjectCipher, verbose_name='Шифр проекта',
                                       on_delete=models.CASCADE,
                                       null=False, related_name='AssemblyBatch_ProjectCipher')
    weight = models.IntegerField(verbose_name='Вес, кг', default=0, null=False, unique=False)


class CustomerOrder(ClassifierBase):
    assembly_batch = models.ManyToManyField(AssemblyBatch, verbose_name='Монтажные партии')
    account = models.CharField(verbose_name='Ответственный (ФИО)', default=None, null=True, max_length=256)
    start = models.DateTimeField(verbose_name="дата начала", null=True, blank=True)
    finish = models.DateTimeField(verbose_name="дата завершения", null=True, blank=True)


class AssemblyBatchConstructionGroup(ClassifierBase):
    assembly_batch = models.ForeignKey(AssemblyBatch, verbose_name='Монтажная партия',
                                       on_delete=models.CASCADE,
                                       null=False, related_name='AssemblyBatchConstructionGroup_AssemblyBatch')
    construction_group = models.ForeignKey(ConstructionGroup, verbose_name='Группа конструкций',
                                           on_delete=models.CASCADE,
                                           null=False, related_name='AssemblyBatchConstructionGroup_construction_group')
    weight = models.IntegerField(verbose_name='Вес, кг', default=0, null=False, unique=False)

    distributed_weight = models.IntegerField(verbose_name="Распределенный вес, кг", default=0, null=False)

    class Meta:
        verbose_name = verbose_name_plural = "⊞ ГКП"
        # constraints = [
        #     models.UniqueConstraint(
        #         fields=[
        #             'assembly_batch',
        #             'construction_group',
        #         ],
        #         name='unique_assemblybatch_and_constructiongroup',
        #     )
        # ]
