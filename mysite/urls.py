from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('polls/', include('polls.urls')),
]

# Esta linha abaixo é o segredo: ela força o Django a carregar e exibir os arquivos 
# de CSS, JS e imagens da pasta static enquanto você testa o projeto no seu computador.
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / "polls" / "static")