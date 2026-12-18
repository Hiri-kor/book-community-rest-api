import datetime

import pytest
from rest_framework.test import APIClient

from books.models import Category, Book, Thread, Comment


BASE_URL = '/api/v1'


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def book():
    category = Category.objects.create(name='소설/시/희곡')
    return Book.objects.create(
        category=category,
        title='소년이 온다',
        description='',
        isbn='9788936434120',
        cover='https://example.com/cover.jpg',
        publisher='창비',
        pub_date=datetime.date(2014, 5, 19),
        author='한강',
        customer_review_rank=10,
    )


@pytest.fixture
def thread(book):
    return Thread.objects.create(
        book=book,
        title='감동적인 이야기',
        content='감상문 내용',
        reading_date=datetime.date(2024, 1, 1),
    )


@pytest.fixture
def comment(thread):
    return Comment.objects.create(thread=thread, content='댓글 내용')


# ---------- 조회 API (F807 ~ F810) ----------

@pytest.mark.django_db
def test_category_list(client, book):
    response = client.get(f'{BASE_URL}/categories/')

    assert response.status_code == 200
    assert response.data == [{'id': book.category.id, 'name': '소설/시/희곡'}]


@pytest.mark.django_db
def test_book_list(client, book):
    response = client.get(f'{BASE_URL}/books/')

    assert response.status_code == 200
    assert set(response.data[0].keys()) == {'id', 'title', 'author', 'isbn', 'cover'}


@pytest.mark.django_db
def test_book_detail_includes_category_threads_and_count(client, book, thread):
    response = client.get(f'{BASE_URL}/books/{book.pk}/')

    assert response.status_code == 200
    assert response.data['category']['name'] == '소설/시/희곡'
    assert response.data['thread_count'] == 1
    assert set(response.data['thread_set'][0].keys()) == {'id', 'title', 'content', 'reading_date'}


@pytest.mark.django_db
def test_book_detail_not_found(client):
    response = client.get(f'{BASE_URL}/books/999/')

    assert response.status_code == 404


@pytest.mark.django_db
def test_thread_list_includes_book_title(client, thread):
    response = client.get(f'{BASE_URL}/threads/')

    assert response.status_code == 200
    assert response.data[0] == {'id': thread.id, 'title': '감동적인 이야기', 'book': {'title': '소년이 온다'}}


@pytest.mark.django_db
@pytest.mark.parametrize('url', ['/categories/', '/books/', '/books/1/', '/threads/'])
def test_read_only_apis_reject_post(client, book, url):
    response = client.post(f'{BASE_URL}{url}')

    assert response.status_code == 405


# ---------- 게시글 API (F811, F812) ----------

@pytest.mark.django_db
def test_thread_detail_get(client, thread, comment):
    response = client.get(f'{BASE_URL}/threads/{thread.pk}/')

    assert response.status_code == 200
    assert response.data['book']['title'] == '소년이 온다'
    assert response.data['comment_count'] == 1
    assert response.data['comment_set'][0]['content'] == '댓글 내용'


@pytest.mark.django_db
def test_thread_detail_put(client, thread):
    data = {'title': '수정된 제목', 'content': '수정된 내용', 'reading_date': '2024-02-01'}
    response = client.put(f'{BASE_URL}/threads/{thread.pk}/', data, format='json')

    assert response.status_code == 200
    thread.refresh_from_db()
    assert thread.title == '수정된 제목'


@pytest.mark.django_db
def test_thread_detail_put_invalid(client, thread):
    response = client.put(f'{BASE_URL}/threads/{thread.pk}/', {'title': ''}, format='json')

    assert response.status_code == 400


@pytest.mark.django_db
def test_thread_detail_delete(client, thread):
    response = client.delete(f'{BASE_URL}/threads/{thread.pk}/')

    assert response.status_code == 204
    assert not Thread.objects.filter(pk=thread.pk).exists()


@pytest.mark.django_db
def test_create_thread(client, book):
    data = {'title': '새 게시글', 'content': '내용', 'reading_date': '2024-03-01'}
    response = client.post(f'{BASE_URL}/books/{book.pk}/threads/', data, format='json')

    assert response.status_code == 201
    assert response.data['book']['id'] == book.pk
    assert Thread.objects.get().book == book


@pytest.mark.django_db
def test_create_thread_invalid(client, book):
    response = client.post(f'{BASE_URL}/books/{book.pk}/threads/', {}, format='json')

    assert response.status_code == 400
    assert Thread.objects.count() == 0


@pytest.mark.django_db
def test_create_thread_rejects_get(client, book):
    response = client.get(f'{BASE_URL}/books/{book.pk}/threads/')

    assert response.status_code == 405


# ---------- 댓글 API (F813, F814) ----------

@pytest.mark.django_db
def test_create_comment(client, thread):
    response = client.post(f'{BASE_URL}/threads/{thread.pk}/comments/', {'content': '새 댓글'}, format='json')

    assert response.status_code == 201
    assert response.data['thread']['title'] == '감동적인 이야기'
    assert Comment.objects.get().thread == thread


@pytest.mark.django_db
def test_create_comment_invalid(client, thread):
    response = client.post(f'{BASE_URL}/threads/{thread.pk}/comments/', {}, format='json')

    assert response.status_code == 400


@pytest.mark.django_db
def test_create_comment_rejects_get(client, thread):
    response = client.get(f'{BASE_URL}/threads/{thread.pk}/comments/')

    assert response.status_code == 405


@pytest.mark.django_db
def test_comment_detail_get(client, comment):
    response = client.get(f'{BASE_URL}/comments/{comment.pk}/')

    assert response.status_code == 200
    assert response.data['content'] == '댓글 내용'
    assert response.data['thread']['title'] == '감동적인 이야기'


@pytest.mark.django_db
def test_comment_detail_put(client, comment):
    response = client.put(f'{BASE_URL}/comments/{comment.pk}/', {'content': '수정된 댓글'}, format='json')

    assert response.status_code == 200
    comment.refresh_from_db()
    assert comment.content == '수정된 댓글'


@pytest.mark.django_db
def test_comment_detail_delete(client, comment):
    response = client.delete(f'{BASE_URL}/comments/{comment.pk}/')

    assert response.status_code == 204
    assert Comment.objects.count() == 0


# ---------- 도서 검색 (F815) ----------

@pytest.mark.django_db
@pytest.mark.parametrize('query', ['소년', '한강'])
def test_book_search_by_title_or_author(client, book, query):
    response = client.get(f'{BASE_URL}/books/search/', {'q': query})

    assert response.status_code == 200
    assert response.data[0]['title'] == '소년이 온다'


@pytest.mark.django_db
def test_book_search_no_result(client, book):
    response = client.get(f'{BASE_URL}/books/search/', {'q': '데미안'})

    assert response.status_code == 200
    assert response.data == []


@pytest.mark.django_db
@pytest.mark.parametrize('params', [{}, {'q': ''}, {'q': '   '}])
def test_book_search_without_query(client, params):
    response = client.get(f'{BASE_URL}/books/search/', params)

    assert response.status_code == 400
    assert response.data == {'message': '검색어를 입력해주세요.'}
