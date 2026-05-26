
#login & token
from rest_framework.authtoken.models import Token
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
#
from pybo.models import Question
from pybo.serializers import QuestionSerializer

def _get_user_from_request(request):
    """Stage 1 임시 — DRF 없이 Token/Session 인증 수동 처리."""
    # 1) 세션 인증 (이미 request.user에 채워짐)
    if request.user.is_authenticated:
        return request.user

    # 2) Token 헤더 직접 파싱
    auth = request.META.get('HTTP_AUTHORIZATION', '')
    if auth.startswith('Token '):
        key = auth[len('Token '):].strip()
        try:
            return Token.objects.get(key=key).user
        except Token.DoesNotExist:
            return None
    return None

@csrf_exempt
def question_list(request):
    if request.method == 'GET':
        # ... 기존 동일
        pass

    elif request.method == 'POST':
        user = _get_user_from_request(request)        # ← 변경
        if user is None:
            return JsonResponse({'detail': '로그인이 필요합니다.'}, status=401)
        data = JSONParser().parse(request)
        serializer = QuestionSerializer(data=data)
        if serializer.is_valid():
            serializer.save(author=user)               # ← 변경
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)


@csrf_exempt
def question_detail(request, pk):
    question = get_object_or_404(Question, pk=pk)

    if request.method == 'GET':
        return JsonResponse(QuestionSerializer(question).data)

    elif request.method == 'PUT':
        user = _get_user_from_request(request)         # ← 변경
        if user != question.author:
            return JsonResponse({'detail': '작성자만 수정할 수 있습니다.'}, status=403)
        # ... 이하 동일

    elif request.method == 'DELETE':
        user = _get_user_from_request(request)         # ← 변경
        if user != question.author:
            return JsonResponse({'detail': '작성자만 삭제할 수 있습니다.'}, status=403)
        question.delete()
        return JsonResponse({}, status=204)



# # login
# from django.http import JsonResponse
# from django.shortcuts import get_object_or_404
# from django.views.decorators.csrf import csrf_exempt
# from rest_framework.parsers import JSONParser
#
# from pybo.models import Question
# from pybo.serializers import QuestionSerializer
#
#
# @csrf_exempt
# def question_list(request):
#     if request.method == 'GET':
#         questions = Question.objects.all().order_by('-create_date')
#         serializer = QuestionSerializer(questions, many=True)
#         return JsonResponse(serializer.data, safe=False)
#
#     elif request.method == 'POST':
#         if not request.user.is_authenticated:
#             return JsonResponse({'detail': '로그인이 필요합니다.'}, status=401)
#         data = JSONParser().parse(request)
#         serializer = QuestionSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save(author=request.user)   # ← 변경
#             return JsonResponse(serializer.data, status=201)
#         return JsonResponse(serializer.errors, status=400)
#
#
# @csrf_exempt
# def question_detail(request, pk):
#     question = get_object_or_404(Question, pk=pk)
#
#     if request.method == 'GET':
#         return JsonResponse(QuestionSerializer(question).data)
#
#     elif request.method == 'PUT':
#         if request.user != question.author:
#             return JsonResponse({'detail': '작성자만 수정할 수 있습니다.'}, status=403)
#         data = JSONParser().parse(request)
#         serializer = QuestionSerializer(question, data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return JsonResponse(serializer.data)
#         return JsonResponse(serializer.errors, status=400)
#
#     elif request.method == 'DELETE':
#         if request.user != question.author:
#             return JsonResponse({'detail': '작성자만 삭제할 수 있습니다.'}, status=403)
#         question.delete()
#         return JsonResponse({}, status=204)
#
#

# 3. APIView
#
# from rest_framework import status
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from django.shortcuts import get_object_or_404
#
# from pybo.models import Question
# from pybo.serializers import QuestionSerializer
#
#
# class QuestionList(APIView):
#     def get(self, request, format=None):
#         questions = Question.objects.all().order_by('-create_date')
#         serializer = QuestionSerializer(questions, many=True)
#         return Response(serializer.data)
#
#     def post(self, request, format=None):
#         serializer = QuestionSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(author=request.user)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
# class QuestionDetail(APIView):
#     def get_object(self, pk):
#         return get_object_or_404(Question, pk=pk)
#
#     def get(self, request, pk, format=None):
#         question = self.get_object(pk)
#         serializer = QuestionSerializer(question)
#         return Response(serializer.data)
#
#     def put(self, request, pk, format=None):
#         question = self.get_object(pk)
#         serializer = QuestionSerializer(question, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, pk, format=None):
#         question = self.get_object(pk)
#         question.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# #
# from rest_framework import status
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from django.shortcuts import get_object_or_404
#
# from pybo.models import Question
# from pybo.serializers import QuestionSerializer
#
# ##STAGE 2 @api_view(['GET', 'POST']) + serializer
# @api_view(['GET', 'POST'])
# def question_list(request):
#     if request.method == 'GET':
#         questions = Question.objects.all().order_by('-create_date')
#         serializer = QuestionSerializer(questions, many=True)
#         return Response(serializer.data)
#
#     elif request.method == 'POST':
#         serializer = QuestionSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(author=request.user)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
# @api_view(['GET', 'PUT', 'DELETE'])
# def question_detail(request, pk):
#     question = get_object_or_404(Question, pk=pk)
#
#     if request.method == 'GET':
#         serializer = QuestionSerializer(question)
#         return Response(serializer.data)
#
#     elif request.method == 'PUT':
#         serializer = QuestionSerializer(question, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     elif request.method == 'DELETE':
#         question.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
#
#
# #
# ##STAGE 1. FBV + Serializers
#
# from django.http import JsonResponse, Http404
# from django.views.decorators.csrf import csrf_exempt
# from rest_framework.parsers import JSONParser
#
# from pybo.models import Question
# from pybo.serializers import QuestionSerializer
#
#
# @csrf_exempt
# def question_list(request):
#     if request.method == 'GET':
#         questions = Question.objects.all().order_by('-create_date')
#         serializer = QuestionSerializer(questions, many=True)
#         return JsonResponse(serializer.data, safe=False)
#
#     elif request.method == 'POST':
#         data = JSONParser().parse(request)
#         serializer = QuestionSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save(author=request.user)  # 임시: 인증 처리는 5단계에서
#             return JsonResponse(serializer.data, status=201)
#         return JsonResponse(serializer.errors, status=400)
#
#
# @csrf_exempt
# def question_detail(request, pk):
#     try:
#         question = Question.objects.get(pk=pk)
#     except Question.DoesNotExist:
#         return JsonResponse({'error': 'Not found'}, status=404)
#
#     if request.method == 'GET':
#         serializer = QuestionSerializer(question)
#         return JsonResponse(serializer.data)
#
#     elif request.method == 'PUT':
#         data = JSONParser().parse(request)
#         serializer = QuestionSerializer(question, data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return JsonResponse(serializer.data)
#         return JsonResponse(serializer.errors, status=400)
#
#     elif request.method == 'DELETE':
#         question.delete()
#         return JsonResponse({}, status=204)