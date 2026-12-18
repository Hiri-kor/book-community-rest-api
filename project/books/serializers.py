from rest_framework import serializers
from .models import Category, Book, Thread, Comment


# F807: 전체 카테고리 조회 (id, name)
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name')


# F808: 전체 도서 조회 (id, title, author, isbn, cover)
class BookListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ('id', 'title', 'author', 'isbn', 'cover')


# F809: 단일 도서 조회 + 카테고리, 게시글 목록, 총 게시글 수
class BookSerializer(serializers.ModelSerializer):
    class ThreadInBookSerializer(serializers.ModelSerializer):
        class Meta:
            model = Thread
            fields = ('id', 'title', 'content', 'reading_date')

    category = CategorySerializer(read_only=True)
    thread_set = ThreadInBookSerializer(many=True, read_only=True)
    thread_count = serializers.IntegerField(source='thread_set.count', read_only=True)

    class Meta:
        model = Book
        fields = '__all__'


# F810: 전체 게시글 조회 (id, title + 대상 도서 제목)
class ThreadListSerializer(serializers.ModelSerializer):
    class BookTitleSerializer(serializers.ModelSerializer):
        class Meta:
            model = Book
            fields = ('title',)

    book = BookTitleSerializer(read_only=True)

    class Meta:
        model = Thread
        fields = ('id', 'title', 'book')


# F811, F812: 단일 게시글 조회/수정/삭제 및 생성
# 입력은 title, content, reading_date만 받고, 대상 도서는 URL로 판별한다.
class ThreadSerializer(serializers.ModelSerializer):
    class BookInThreadSerializer(serializers.ModelSerializer):
        class Meta:
            model = Book
            fields = ('id', 'title')

    class CommentInThreadSerializer(serializers.ModelSerializer):
        class Meta:
            model = Comment
            fields = ('id', 'content', 'created_at', 'updated_at')

    book = BookInThreadSerializer(read_only=True)
    comment_set = CommentInThreadSerializer(many=True, read_only=True)
    comment_count = serializers.IntegerField(source='comment_set.count', read_only=True)

    class Meta:
        model = Thread
        fields = '__all__'


# F813, F814: 댓글 생성 및 단일 댓글 조회/수정/삭제 (+ 대상 게시글 제목)
# 입력은 content만 받고, 대상 게시글은 URL로 판별한다.
class CommentSerializer(serializers.ModelSerializer):
    class ThreadTitleSerializer(serializers.ModelSerializer):
        class Meta:
            model = Thread
            fields = ('id', 'title')

    thread = ThreadTitleSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = '__all__'
