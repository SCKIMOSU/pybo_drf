from rest_framework import serializers
from pybo.models import Question


class QuestionSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')
    vote_count = serializers.SerializerMethodField()

    class Meta:
        model = Question
        fields = ['id', 'subject', 'content', 'author',
                  'create_date', 'modify_date', 'vote_count']
        read_only_fields = ['create_date', 'modify_date']

    def get_vote_count(self, obj):
        return obj.voter.count()