from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Task(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# --- NOVA RELAÇÃO 1:1 ---
class TaskDetail(models.Model):
    # O OneToOneField garante que cada Task tenha apenas um TaskDetail associado
    task = models.OneToOneField(Task, on_delete=models.CASCADE, primary_key=True)
    additional_notes = models.TextField(blank=True, null=True)
    priority = models.CharField(
        max_length=10, 
        choices=[('baixa', 'Baixa'), ('media', 'Média'), ('alta', 'Alta')], 
        default='media'
    )

    def __str__(self):
        return f"Detalhes da tarefa: {self.task.title}"
    
class TaskDetail(models.Model):
    task = models.OneToOneField(Task, on_delete=models.CASCADE, primary_key=True)
    additional_notes = models.TextField(blank=True, null=True)
    priority = models.IntegerField(default=1)