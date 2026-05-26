from django.urls import path
from pybo import api_views

urlpatterns = [
    path('questions/', api_views.question_list),
    path('questions/<int:pk>/', api_views.question_detail),
]


# # 3. APIView  사용 urls
#
# from django.urls import path
# from pybo import api_views
#
# urlpatterns = [
#     path('questions/', api_views.QuestionList.as_view()),
#     path('questions/<int:pk>/', api_views.QuestionDetail.as_view()),
# ]

# ##STAGE 1. FBV + Serializers  사용 urls
# ## STAGE 2 @api_view(['GET', 'POST']) + serializer 사용 urls
# from django.urls import path
# from pybo import api_views
#
# urlpatterns = [
#     path('questions/', api_views.question_list),
#     path('questions/<int:pk>/', api_views.question_detail),
# ]