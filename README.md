# pybo-drf

 강의용 Django REST Framework 6단계 진화 실습 프로젝트.

## 요구 사항

- Python 3.8+
- Django 4.2 LTS
- djangorestframework 3.15+

## 실행

```bash
python -m venv venv
source venv/bin/activate              # Linux/macOS
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## 6단계 진화

| Stage | View 스타일 | 파일 |
|-------|-------------|------|
| 1 | csrf_exempt + FBV | pybo/api_views.py |
| 2 | @api_view | (동일 파일 갈아끼움) |
| 3 | APIView (CBV) | |
| 4 | mixins + GenericAPIView | |
| 5 | generics.ListCreateAPIView | |
| 6 | ModelViewSet + Router | |

