# 도서 커뮤니티 REST API

SSAFY 16기 관통 프로젝트(2인 페어, 본인 역할: 구현 담당)를 SSAFY GitLab에서 옮겨 왔습니다. (2026.11)

## 👥 팀원

| 이름 | 역할 |
|---|---|
| 팀원1 (본인) | 기능 구현 (Driver) |
| 팀원2 | 코드 리뷰 및 검토 (Reviewer) |

## 🛠 기술 스택

- Python 3.11
- Django 5.2
- Django REST Framework
- Postman, Visual Studio Code

## 📁 프로젝트 구조

```
book-community-rest-api/
├── project/
│   ├── mypjt/              # 프로젝트 설정 (settings, urls)
│   ├── books/
│   │   ├── fixtures/       # 초기 데이터 (categories, books, threads, comments)
│   │   ├── tests/          # pytest 테스트 코드
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── manage.py
│   ├── pytest.ini
│   └── requirements.txt
└── README.md
```

## 🚀 실행 방법

```bash
# 0. 프로젝트 폴더로 이동
cd project

# 1. 가상환경 생성 및 활성화
python -m venv venv
source venv/Scripts/activate

# 2. 패키지 설치
pip install -r requirements.txt

# 3. 마이그레이션 및 초기 데이터 로드
python manage.py migrate
python manage.py loaddata categories.json books.json threads.json comments.json

# 4. 서버 실행
python manage.py runserver

# 테스트 실행
pytest
```

fixture는 SSAFY 제공 데이터라 포함하지 않았고, 같은 형식의 샘플 데이터로 대체했습니다.

---

## 🌿 Git 협업 규칙

### Branch 전략 (GitHub Flow 기반)

| 브랜치 | 용도 |
|---|---|
| `master` | 항상 동작하는 최종 코드. 직접 작업하지 않고 merge만 한다 |
| `feature/<기능명>` | 기능 단위 개발 브랜치 (예: `feature/models`, `feature/thread-api`) |
| `fix/<내용>` | 버그 수정 브랜치 |
| `docs/<내용>` | 문서 작업 브랜치 |

- 작업 전 `master`를 최신화(`git pull`)한 뒤 브랜치를 생성한다.
- 작업 완료 후 Merge Request를 생성하고, 팀원 확인 후 `master`에 merge한다.
- merge가 끝난 브랜치는 삭제한다.

### Commit 메시지 규칙

```
<type>: <요약> (#요구사항번호)
```

| type | 설명 |
|---|---|
| `feat` | 새로운 기능 추가 |
| `fix` | 버그 수정 |
| `docs` | 문서 수정 (README 등) |
| `refactor` | 동작 변화 없는 코드 개선 |
| `style` | 포맷팅, 세미콜론 등 코드 의미에 영향 없는 수정 |
| `test` | 테스트 코드 추가/수정 |
| `chore` | 설정, 패키지, 데이터 등 기타 작업 |

- 요약은 한국어로, 무엇을 했는지 명확하게 작성한다.
- 하나의 커밋에는 하나의 목적만 담는다.
- 하나의 요구사항(view 함수, 모델 등) 구현이 끝나 동작을 확인했을 때 커밋한다.

```
feat: Book, Category 모델 구현 (#F802, #F803)
fix: thread_detail PUT 요청 시 유효성 검사 누락 수정 (#F811)
docs: README 실행 방법 추가
```

### 리뷰 방식

- 팀원1이 `feature/*` 브랜치에서 구현 후 Merge Request를 생성한다.
- 팀원2가 MR에서 코드를 검토하고 코멘트를 남긴다.
- 리뷰 반영이 끝나면 `master`에 merge한다.

### 사용한 브랜치 정리

| 브랜치 | 담당 | 내용 |
|---|---|---|
| `feature/books-api` | 팀원1 (구현) / 팀원2 (리뷰) | 프로젝트 구성, 모델, Serializer, 전체 API, 검색, 테스트 |

---

## 📌 주요 기능

### 모델 (ERD)

```
Category 1 ──< N Book 1 ──< N Thread 1 ──< N Comment
```

| 모델 | 필드 | 관계 |
|---|---|---|
| `Category` | `name` | — |
| `Book` | `title`, `description`, `isbn`, `cover`, `publisher`, `pub_date`, `author`, `customer_review_rank` | `category` → Category (N:1) |
| `Thread` | `title`, `content`, `reading_date`, `created_at`, `updated_at` | `book` → Book (N:1) |
| `Comment` | `content`, `created_at`, `updated_at` | `thread` → Thread (N:1) |

### API 목록

모든 URL은 `/api/v1/` 하위에 있습니다. 허용되지 않은 Method는 `405`, 없는 리소스는 `404`, 유효하지 않은 입력은 `400`을 응답합니다.

| 번호 | Method | URL | 설명 | 응답 |
|---|---|---|---|---|
| F807 | GET | `/categories/` | 전체 카테고리 조회 (id, name) | 200 |
| F808 | GET | `/books/` | 전체 도서 조회 (id, title, author, isbn, cover) | 200 |
| F809 | GET | `/books/<book_pk>/` | 단일 도서 + 카테고리, 게시글 목록, 게시글 수 | 200 |
| F810 | GET | `/threads/` | 전체 게시글 (id, title, 도서 제목) | 200 |
| F811 | GET | `/threads/<thread_pk>/` | 단일 게시글 + 대상 도서, 댓글 목록, 댓글 수 | 200 |
|  | PUT | `/threads/<thread_pk>/` | 게시글 수정 (title, content, reading_date) | 200 |
|  | DELETE | `/threads/<thread_pk>/` | 게시글 삭제 | 204 |
| F812 | POST | `/books/<book_pk>/threads/` | 해당 도서에 게시글 생성 | 201 |
| F813 | POST | `/threads/<thread_pk>/comments/` | 해당 게시글에 댓글 생성 (content) | 201 |
| F814 | GET | `/comments/<comment_pk>/` | 단일 댓글 + 대상 게시글 제목 | 200 |
|  | PUT | `/comments/<comment_pk>/` | 댓글 수정 (content) | 200 |
|  | DELETE | `/comments/<comment_pk>/` | 댓글 삭제 | 204 |
| F815 | GET | `/books/search/?q=<검색어>` | 도서 제목·작가 검색 (심화) | 200 / 400 |

**URL 설계 포인트 (RESTful)**
- 리소스는 복수 명사(`books`, `threads`, `comments`)로, 동작은 HTTP Method로 표현했다.
- 게시글·댓글 생성은 소속 관계를 URL로 표현했다 (`/books/1/threads/`, `/threads/1/comments/`). 대상 도서나 게시글을 요청 body가 아니라 URL로 판별한다.
- 검색은 리소스를 식별하는 것이 아니라 목록을 걸러내는 조건이므로 path 대신 query string(`?q=`)을 사용했다.

### 도서 검색 (F815) 응답 예시

```http
GET /api/v1/books/search/?q=샘플 도서 1   → 200 [{"id": 1, "title": "샘플 도서 1", "author": "샘플 작가 A", ...}]
GET /api/v1/books/search/?q=샘플 작가 A   → 200 [샘플 작가 A의 도서 3권]
GET /api/v1/books/search/?q=              → 400 {"message": "검색어를 입력해주세요."}
```

### 테스트

`pytest` + `pytest-django`로 모든 API의 정상/예외 케이스(200·201·204·400·404·405)를 검증한다. (28개 테스트 통과)

### 실행 결과

요구사항별 실행 결과 캡처는 [screenshots/README.md](screenshots/README.md)에 정리했습니다.

---

## 📚 학습 내용

### 1. 모델 관계와 ORM

#### N:1 관계와 ForeignKey
- `Category ← Book ← Thread ← Comment`를 `ForeignKey`로 연결했다. N쪽 모델이 1쪽 모델을 참조하는 외래키를 가진다.
- `on_delete=models.CASCADE`로 설정해 도서가 삭제되면 그 도서의 게시글과 댓글도 함께 삭제되도록 했다.

```python
class Thread(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
```

#### 역참조 (`_set`)
- 1쪽에서 N쪽 데이터는 `모델명소문자_set`으로 조회한다. (`book.thread_set`, `thread.comment_set`)
- Serializer의 필드 이름을 `thread_set`, `comment_set`으로 지으면 역참조 매니저와 자동으로 연결된다.

#### fixture와 loaddata 순서
- 각 fixture는 참조하는 대상의 pk를 담고 있어서, 참조 대상이 먼저 DB에 있어야 한다.
- 그래서 `categories → books → threads → comments` 순서로 로드했다.

```bash
python manage.py loaddata categories.json books.json threads.json comments.json
```

#### Q 객체로 OR 검색
- `filter()`에 조건을 여러 개 넣으면 AND로 묶인다. 제목 **또는** 작가로 검색하려고 `Q` 객체와 `|`를 사용했다.

```python
Book.objects.filter(Q(title__icontains=query) | Q(author__icontains=query))
```

### 2. Serializer

#### 중첩 Serializer
- Serializer 안에 다른 Serializer를 선언하면 연관 데이터를 함께 응답할 수 있다.
- 요구사항마다 필요한 필드가 달라서(게시글 목록엔 도서 제목만, 게시글 상세엔 도서 id와 제목) 용도별로 작은 Serializer를 따로 만들었다.

```python
class ThreadListSerializer(serializers.ModelSerializer):
    class BookTitleSerializer(serializers.ModelSerializer):
        class Meta:
            model = Book
            fields = ('title',)

    book = BookTitleSerializer(read_only=True)
```

#### `read_only`와 `save(인자)`
- 외래키 필드를 `read_only=True`로 두면 요청 body에 대상 도서를 넣지 않아도 유효성 검사를 통과한다.
- 대상은 URL에서 받은 pk로 조회해서 `save()`에 직접 넘겨준다.

```python
book = get_object_or_404(Book, pk=book_pk)
serializer = ThreadSerializer(data=request.data)
if serializer.is_valid(raise_exception=True):
    serializer.save(book=book)
```

#### `source`로 개수 필드 만들기
- `source`에 역참조의 `count`를 지정하면 별도 메서드 없이 게시글 수와 댓글 수를 응답에 넣을 수 있다.

```python
thread_count = serializers.IntegerField(source='thread_set.count', read_only=True)
```

### 3. REST API 설계

#### RESTful URL 설계
- 리소스는 복수 명사로 표현하고(`/books/`, `/threads/`), 조회·수정·삭제 같은 동작은 URL이 아니라 HTTP Method로 구분했다.
- 게시글과 댓글을 만들 때는 소속 관계를 URL에 드러냈다. (`POST /books/1/threads/`, `POST /threads/1/comments/`)

#### Path vs Query string
- **Path**: 특정 리소스를 **식별**할 때 사용한다. → `/books/1/`
- **Query string**: 목록을 **걸러내는 조건**을 줄 때 사용한다. → `/books/search/?q=한강`
- 검색어는 리소스를 가리키는 값이 아니라 조건이라서 query string으로 받았다. 값이 없거나 공백만 있을 때는 400과 안내 메시지를 응답했다.

### 4. 테스트와 협업

#### pytest-django로 API 테스트
- `APIClient`로 실제 URL에 요청을 보내고 상태 코드와 응답 데이터를 검증했다.
- 정상 케이스뿐 아니라 400(잘못된 입력), 404(없는 리소스), 405(허용되지 않은 method) 같은 예외 케이스도 테스트했다. (총 28개)

```python
@pytest.mark.django_db
def test_create_thread_rejects_get(client, book):
    response = client.get(f'{BASE_URL}/books/{book.pk}/threads/')
    assert response.status_code == 405
```

#### pytest fixture 재사용
- `book → thread → comment` 순서로 fixture가 서로를 인자로 받게 만들어서, 테스트 함수는 필요한 fixture만 선언하면 된다.
- `@pytest.mark.parametrize`로 입력값만 다른 테스트(빈 검색어, 공백 검색어 등)를 하나의 함수로 묶었다.

```python
@pytest.fixture
def thread(book):
    return Thread.objects.create(book=book, title='감동적인 이야기', ...)
```

#### 커밋 메시지 컨벤션
- `type: 요약 (#요구사항번호)` 형식으로 커밋해서, 커밋 목록만 봐도 어떤 요구사항이 언제 구현됐는지 알 수 있게 했다.
- 하나의 커밋에는 하나의 목적(모델, Serializer, 조회 API 등)만 담았다.

```
feat: 게시글 상세 조회/수정/삭제 및 생성 API 구현 (#F811, #F812)
test: books API 테스트 코드 작성
docs: 요구사항별 실행 결과 캡처 및 정리 README 추가
```

## 💬 느낀 점

### 팀원1

같은 모델이라도 요구사항마다 필요한 필드가 달라, Serializer를 용도별로 나눠 설계하는 것이 중요하다는 것을 느꼈다.
게시글과 댓글을 생성할 때 대상을 URL로 판별하면서, RESTful한 URL 설계가 API를 더 직관적으로 만든다는 것을 알게 됐다.
테스트 코드를 먼저 갖춰두니 기능을 추가하거나 고칠 때도 기존 API가 깨지지 않았다는 확신을 가질 수 있었다.

### 팀원2

코드를 리뷰하면서 모델의 N:1 관계가 Serializer와 API 응답에 어떻게 반영되는지 이해할 수 있었다.
요구사항과 구현을 비교하며 정상 응답뿐 아니라 잘못된 입력과 허용되지 않은 HTTP Method도 확인하는 것이 중요하다고 느꼈다.
팀원과 코드를 함께 검토하는 과정에서 서로의 구현 의도를 이해하고, 근거를 바탕으로 의견을 나누는 협업의 중요성을 배웠다.
